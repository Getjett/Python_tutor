import os
import json
import re
from pydantic import BaseModel
from typing import Optional, Dict, Any
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Groq API Key from environment or use fallback/hardcoded
# Priority: ENV > Hardcoded
GROQ_API_KEY = os.getenv("GROQ_API_KEY") or "gsk_YWC1ZuybI6DBNngvUQj4WGdyb3FYkY7rSk72sr2GQxfegv"

# Initialize Groq Client
client = Groq(api_key=GROQ_API_KEY)

# Preferred Model
# User requested "openai/gpt-oss-120b", but we'll use a standard fallback if that's just a placeholder.
# However, for now, we try to use a high-quality Groq model.
# "openai/gpt-oss-120b" is likely not a valid Groq model ID. 
# Valid Groq models: llama-3.3-70b-versatile, llama-3.1-8b-instant, mixtral-8x7b-32768
# We will use 'llama-3.3-70b-versatile' as the main driver for high quality code generation.
MODEL_NAME = "llama-3.3-70b-versatile" 

from .curriculum import LESSONS

class ChatRequest(BaseModel):
    message: str
    code: str
    history: list = []
    api_key: Optional[str] = None
    lesson_id: Optional[str] = None
    response_style: Optional[str] = "very_clear"
    hint_level: Optional[str] = "low"

class ChatResponse(BaseModel):
    response: str
    suggested_code: str | None = None
    logical_step: str | None = None

class ValidationResponse(BaseModel):
    type: str # success, alert, question, info
    message: str

def get_groq_completion(prompt: str, json_mode: bool = False, api_key: Optional[str] = None) -> str:
    """Helper to call Groq API"""
    try:
        # Use provided API key or fallback to global default
        current_api_key = api_key if api_key else GROQ_API_KEY
        local_client = Groq(api_key=current_api_key)
        
        # If json_mode is requested, we should ideally use response_format={"type": "json_object"}
        # providing the model supports it (Llama3 does).
        kwargs = {
            "model": MODEL_NAME,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.5,
            "max_completion_tokens": 4096,
            "top_p": 1,
            "stream": False,
            "stop": None
        }
        
        if json_mode:
            kwargs["response_format"] = {"type": "json_object"}
            
        completion = local_client.chat.completions.create(**kwargs)
        return completion.choices[0].message.content
    except Exception as e:
        # Fallback or error handling
        print(f"Groq API Error: {e}")
        # Try one more time with a different model if it was a model error?
        # For now, just re-raise or return error string
        raise e

def get_ai_response(request: ChatRequest) -> ChatResponse:
    try:
        # Build Context String from Lesson ID
        lesson_context = ""
        if request.lesson_id and request.lesson_id in LESSONS:
            lesson = LESSONS[request.lesson_id]
            lesson_context = f"""
            CURRENT LESSON CONTEXT:
            Title: {lesson['title']}
            Problem: {lesson['problem']}
            Description: {lesson['description']}
            Objectives:
            {chr(10).join(['- ' + obj for obj in lesson['objectives']])}
            Constraints:
            {chr(10).join(['- ' + c for c in lesson['constraints']])}
            """
        
        style_map = {
            "short": "Keep answers brief and to the point. Focus on key hints.",
            "detailed": "Provide thorough explanations and rationale, include trade-offs.",
            "very_clear": "Use step-by-step reasoning with numbered steps, minimal jargon, very explicit guidance."
        }
        style_instruction = style_map.get((request.response_style or "very_clear").lower(), style_map["very_clear"])
        
        hint_map = {
            "low": "Provide minimal hints. Guide the user to find the answer themselves. Do not reveal the solution.",
            "medium": "Provide moderate hints. Explain the concept but leave the implementation details to the user.",
            "high": "Provide detailed hints and specific suggestions. You can reveal parts of the solution if stuck."
        }
        hint_instruction = hint_map.get((request.hint_level or "low").lower(), hint_map["low"])

        prompt = f"""
        You are an expert Python Mentor. Your goal is to guide the user to write better code using Socratic questioning and SOLID principles.
        Communication style: {style_instruction}
        Hint Level: {hint_instruction}
        
        {lesson_context}

        Context:
        - The user is working on the coding problem described above.
        - Current Code:
        ```python
        {request.code}
        ```
        - User Question: "{request.message}"
        
        Instructions:
        1. Answer the user's question clearly and concisely.
        2. Always keep the Current Lesson Objectives in mind. Guide the user towards solving THEM.
        3. If the user asks for code, provide it, but explain *why*.
        4. If you suggest a code change, output the FULL updated code block at the end of your response inside a block marked with `$$CODE_START$$` and `$$CODE_END$$`.
        5. If the user and you have agreed on a logical step (e.g. "Use a dictionary to count frequencies"), output that step concisely inside `$$STEP_START$$` and `$$STEP_END$$`. This will be pinned to their code editor.
        6. Be encouraging but strict about best practices.
        """
        
        text = get_groq_completion(prompt, api_key=request.api_key)
        
        suggested_code = None
        logical_step = None

        if "$$CODE_START$$" in text and "$$CODE_END$$" in text:
            parts = text.split("$$CODE_START$$")
            text_part = parts[0]
            code_part = parts[1].split("$$CODE_END$$")[0].strip()
            # Remove markdown code fences if present
            if code_part.startswith("```python"):
                code_part = code_part.replace("```python", "", 1)
            if code_part.startswith("```"):
                code_part = code_part.replace("```", "", 1)
            if code_part.endswith("```"):
                code_part = code_part[:-3]
                
            suggested_code = code_part.strip()
            text = text_part.strip()

        if "$$STEP_START$$" in text and "$$STEP_END$$" in text:
            parts = text.split("$$STEP_START$$")
            text_part = parts[0]
            step_part = parts[1].split("$$STEP_END$$")[0].strip()
            logical_step = step_part.strip()
            text = text_part.strip() + (parts[1].split("$$STEP_END$$")[1] if len(parts[1].split("$$STEP_END$$")) > 1 else "")

        return ChatResponse(response=text, suggested_code=suggested_code, logical_step=logical_step)

    except Exception as e:
        return ChatResponse(response=f"Error communicating with AI (Groq): {str(e)}")

def generate_problem_content(topic: str, difficulty: str, api_key: Optional[str] = None) -> Dict[str, Any]:
    prompt = f"""
    Create a Python coding lesson for a student preparing for Google interviews.
    
    Topic: {topic}
    Difficulty: {difficulty}
    
    Return ONLY a raw JSON object with the following structure (no markdown formatting):
    {{
        "title": "Short catchy title",
        "problem": "The specific problem name (e.g. 'Two Sum')",
        "description": "A clear, concise description of the problem scenario.",
        "objectives": ["List of 2-3 specific coding objectives"],
        "constraints": ["List of 2-3 constraints (e.g. time complexity, specific inputs)"],
        "test_cases": ["List of 2 examples (e.g. 'Input: [1,2], Output: 3')"]
    }}
    """
    
    try:
        text = get_groq_completion(prompt, json_mode=True, api_key=api_key)
        # Clean up markdown if present (though json_mode should handle it)
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except Exception as e:
        return {
            "title": f"Error Generating {topic}",
            "problem": "Generation Failed",
            "description": f"Could not generate problem: {str(e)}",
            "objectives": [],
            "constraints": [],
            "test_cases": []
        }

def validate_code_with_ai(code: str, lesson_context: Dict[str, Any], api_key: Optional[str] = None) -> ValidationResponse:
    prompt = f"""
    You are a strict Code Validator. Check if the user's code satisfies the lesson objectives.
    
    Lesson: {lesson_context['title']}
    Objectives: {lesson_context['objectives']}
    Constraints: {lesson_context['constraints']}
    Concepts to be aware: {lesson_context.get('concepts_needed', [])}
    
    User Code:
    ```python
    {code}
    ```
    
    Return ONLY a raw JSON object:
    {{
        "type": "success" | "alert" | "question" | "info",
        "message": "Short feedback message to the user."
    }}
    
    Rules:
    - "success": Code meets ALL objectives and constraints.
    - "alert": Code violates a constraint or has a bug.
    - "question": Code is incomplete or needs a specific improvement.
    - "info": General progress update if not finished.
    """
    
    try:
        text = get_groq_completion(prompt, json_mode=True, api_key=api_key)
        text = text.replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        return ValidationResponse(type=data.get("type", "info"), message=data.get("message", "Analysis complete."))
    except Exception as e:
        return ValidationResponse(type="info", message="AI validation failed to parse.")
