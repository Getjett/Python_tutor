from fastapi import FastAPI, Request, HTTPException, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uuid
import sys
import subprocess
import tempfile
import os

from .curriculum import get_initial_state, get_guidance, COURSES, LESSONS
from .ai_mentor import get_ai_response, generate_problem_content, validate_code_with_ai, ChatRequest, ChatResponse
from .db import save_progress, get_progress, get_all_progress
from .problems_data import (
    get_all_problems_metadata,
    PROBLEM_POOL,
    get_concept_groups_metadata,
    get_technique_groups_metadata,
    get_group_problem_content,
)

# Inject Problem Pool into LESSONS so they are valid for lookup/validation
for p in PROBLEM_POOL:
    LESSONS[p['id']] = p['content']
for group in get_concept_groups_metadata():
    for m in group["problems"]:
        c = get_group_problem_content(m["id"])
        if c:
            LESSONS[m["id"]] = c
for group in get_technique_groups_metadata():
    for m in group["problems"]:
        c = get_group_problem_content(m["id"])
        if c:
            LESSONS[m["id"]] = c

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key="super-secret-key-change-this")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# --- In-Memory Store for Generated Lessons (cleared on restart) ---
DYNAMIC_LESSONS = {}

class UserAction(BaseModel):
    code: str
    lesson_id: str
    cursor_pos: int
    api_key: Optional[str] = None

class ProgressRequest(BaseModel):
    lesson_id: str
    code: str
    history: List[Any]
    status: str

class GenerateProblemRequest(BaseModel):
    topic: str
    difficulty: str
    api_key: Optional[str] = None

class ExecuteRequest(BaseModel):
    code: str

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login(request: Request, username: str = Form(...), password: str = Form(...)):
    if username == "admin" and password == "admin":
        request.session["user"] = username
        return RedirectResponse(url="/", status_code=303)
    return HTMLResponse(status_code=401)

@app.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    user = request.session.get("user")
    if not user:
        return RedirectResponse(url="/login")
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/courses")
async def get_courses():
    all_courses = [c.copy() for c in COURSES] # Deep copy not needed but safe to copy list
    
    if DYNAMIC_LESSONS:
        custom_course = {
            "title": "Custom Challenges",
            "lessons": list(DYNAMIC_LESSONS.keys())
        }
        all_courses.append(custom_course)

    return {
        "courses": all_courses,
        "progress": get_all_progress()
    }

@app.get("/api/catalog")
async def get_catalog():
    return {
        "problems": get_all_problems_metadata(),
        "progress": get_all_progress()
    }

@app.get("/api/concepts")
async def get_concepts():
    return {
        "groups": get_concept_groups_metadata(),
        "progress": get_all_progress()
    }

@app.get("/api/techniques")
async def get_techniques():
    return {
        "groups": get_technique_groups_metadata(),
        "progress": get_all_progress()
    }

@app.get("/api/lesson/{lesson_id}")
async def get_lesson(lesson_id: str):
    # Check Static Lessons
    lesson = LESSONS.get(lesson_id)
    
    # Check Dynamic Lessons
    if not lesson:
        lesson = DYNAMIC_LESSONS.get(lesson_id)

    if not lesson:
        return {"error": "Lesson not found"}
    
    saved_data = get_progress(lesson_id)
    
    return {
        "lesson_id": lesson_id,
        "content": {
            "title": lesson["title"],
            "problem": lesson["problem"],
            "description": lesson["description"],
            "objectives": lesson["objectives"],
            "constraints": lesson["constraints"],
            "test_cases": lesson["test_cases"],
            "pseudocode": lesson.get("pseudocode"),
            "concepts_needed": lesson.get("concepts_needed", [])
        },
        "saved_state": saved_data
    }

@app.post("/api/save")
async def save_user_progress(data: ProgressRequest):
    save_progress(data.lesson_id, data.code, data.history, data.status)
    return {"status": "success"}

@app.get("/api/start")
async def start_lesson():
    # Default to the first lesson of the first course if no history
    return get_initial_state("hello_world")

@app.post("/api/guide")
async def guide_user(action: UserAction):
    # 1. Try static validator (Regex/Heuristic)
    static_result = get_guidance(action.lesson_id, action.code, action.cursor_pos)
    
    # If static validator gives a definitive result (success/alert/question), return it
    if static_result.get("type") in ["success", "alert", "question"]:
        return static_result
        
    # 2. If static validator returns "info" (neutral) OR it's a dynamic lesson without a validator
    #    AND we have an API Key, try AI Validation.
    lesson = LESSONS.get(action.lesson_id) or DYNAMIC_LESSONS.get(action.lesson_id)
    
    if lesson and action.api_key:
        # Don't overuse AI: Only if the user explicitly clicked "EXECUTE" (which calls this endpoint)
        # The frontend calls this endpoint.
        ai_result = validate_code_with_ai(action.code, lesson, action.api_key)
        return ai_result.dict()

    return static_result

@app.post("/api/chat", response_model=ChatResponse)
async def chat_with_mentor(request: ChatRequest):
    # Inject dynamic lesson context if needed
    if request.lesson_id in DYNAMIC_LESSONS:
        # We need to temporarily add it to LESSONS so ai_mentor can read it
        # Or better, update ai_mentor to accept the lesson object.
        # For now, let's just monkey-patch it into LESSONS for the duration of the request context
        # Actually, simpler: just add to LESSONS globally if not present
        if request.lesson_id not in LESSONS:
            LESSONS[request.lesson_id] = DYNAMIC_LESSONS[request.lesson_id]
            
    return get_ai_response(request)

@app.post("/api/generate_problem")
async def generate_problem(req: GenerateProblemRequest):
    content = generate_problem_content(req.topic, req.difficulty, req.api_key)
    
    if "error" in content:
        raise HTTPException(status_code=500, detail=content["error"])
        
    # Create a unique ID
    safe_topic = req.topic.lower().replace(" ", "_")
    lesson_id = f"gen_{safe_topic}_{uuid.uuid4().hex[:6]}"
    
    # Store in memory
    DYNAMIC_LESSONS[lesson_id] = content
    
    # Also add to global LESSONS so validation works
    LESSONS[lesson_id] = content
    
    return {
        "lesson_id": lesson_id,
        "content": content
    }

@app.post("/api/execute")
async def execute_code(request: ExecuteRequest):
    # Create a temporary file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(request.code)
        temp_path = f.name
    
    try:
        # Run the code
        result = subprocess.run(
            [sys.executable, temp_path],
            capture_output=True,
            text=True,
            timeout=5 # Timeout to prevent infinite loops
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {
            "stdout": "",
            "stderr": "Execution timed out (limit: 5s)",
            "exit_code": -1
        }
    except Exception as e:
        return {
            "stdout": "",
            "stderr": str(e),
            "exit_code": -1
        }
    finally:
        # Clean up
        if os.path.exists(temp_path):
            os.remove(temp_path)
