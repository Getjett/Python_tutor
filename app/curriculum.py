import re

# --- Heuristic Helpers ---
def has_print(code):
    return re.search(r"print\s*\(", code)

def has_variable(code, var_name):
    return re.search(rf"{var_name}\s*=", code)

def has_class(code, class_name):
    return re.search(rf"class\s+{class_name}\b", code, re.IGNORECASE)

def has_method(code, method_name):
    return re.search(rf"def\s+{method_name}\b", code, re.IGNORECASE)

def has_import(code, module_name):
    return re.search(rf"import\s+{module_name}\b", code) or re.search(rf"from\s+{module_name}\s+import", code)

# --- Validators ---
def validate_hello_world(code):
    if not has_print(code):
        return {"type": "question", "message": "How do we output text to the console in Python?"}
    if 'print("Hello, World!")' not in code and "print('Hello, World!')" not in code:
        return {"type": "suggestion", "message": "Make sure to print exactly 'Hello, World!'"}
    return {"type": "success", "message": "Perfect! You've written your first Python program."}

def validate_variables(code):
    if not has_variable(code, "x"):
        return {"type": "question", "message": "Create a variable named 'x' and assign it a value."}
    return {"type": "success", "message": "Good job assigning a variable."}

def validate_lists(code):
    if not has_variable(code, "fruits"):
        return {"type": "question", "message": "Create a list named 'fruits'."}
    if "[" not in code or "]" not in code:
        return {"type": "suggestion", "message": "Lists are defined using square brackets []."}
    return {"type": "success", "message": "List created successfully."}

def validate_loops(code):
    if "for " not in code or " in " not in code:
        return {"type": "question", "message": "How do we iterate over a sequence in Python? Try a 'for' loop."}
    return {"type": "success", "message": "Loop structure looks correct."}

def validate_functions(code):
    if not has_method(code, "add"):
        return {"type": "question", "message": "Define a function named 'add'."}
    return {"type": "success", "message": "Function defined."}

def validate_solid_1(code):
    """SRP: User class should not handle DB or Email."""
    if not has_class(code, "User"):
        return {"type": "question", "message": "Let's start by defining the `User` class. How do we do that in Python?"}
    if not has_method(code, "__init__"):
        return {"type": "question", "message": "The `User` class needs to initialize its attributes (e.g., name, email). Don't forget `__init__`."}
    if has_method(code, "save") or has_method(code, "save_to_db"):
         return {"type": "alert", "message": "⚠️ SRP Violation: The `User` class is a data model. Should it also be responsible for saving itself to the database? Consider separating concerns."}
    if has_method(code, "send_email") or has_method(code, "email_user"):
         return {"type": "alert", "message": "⚠️ SRP Violation: Sending emails is a notification concern. If the email service changes, we shouldn't have to modify the `User` class."}
    if "self.name" in code or "self.email" in code:
        return {"type": "success", "message": "Great! You have a clean User model. Now, let's create a separate class for handling persistence. Maybe `UserRepository`?"}
    return {"type": "info", "message": "Defining attributes..."}

def validate_solid_2(code):
    """OCP/DIP: Use abstractions."""
    if not has_class(code, "UserRepository"):
         return {"type": "question", "message": "Let's define a `UserRepository` class to handle database operations."}
    if not has_method(code, "save"):
        return {"type": "suggestion", "message": "The `UserRepository` needs a `save` method that takes a `User` object."}
    return {"type": "info", "message": "Good progress."}

# --- Course Registry ---
COURSES = [
    {
        "id": "beginner_python",
        "title": "Python Basics",
        "description": "Start your journey with Python fundamentals.",
        "lessons": ["hello_world", "variables", "lists_intro", "loops_basics", "control_flow"]
    },
    {
        "id": "intermediate_python",
        "title": "Intermediate Python",
        "description": "Functions, Data Structures, and OOP.",
        "lessons": ["functions_1", "dictionaries_sets", "file_io", "error_handling", "oop_basics"]
    },
    {
        "id": "advanced_python",
        "title": "Advanced Python",
        "description": "Deep dive into language features.",
        "lessons": ["decorators_1", "generators_yield", "context_managers"]
    },
    {
        "id": "advanced_architecture",
        "title": "Software Architecture",
        "description": "Master software design principles (SOLID).",
        "lessons": ["solid_1", "solid_2"]
    }
]

LESSONS = {
    # --- BEGINNER ---
    "hello_world": {
        "title": "Hello World",
        "problem": "Your First Program",
        "description": "Write a program that prints 'Hello, World!' to the console.",
        "objectives": ["Use the print() function.", "Output the exact string 'Hello, World!'."],
        "constraints": ["None"],
        "test_cases": ["Output should be 'Hello, World!'"],
        "validator": validate_hello_world
    },
    "variables": {
        "title": "Variables & Types",
        "problem": "Storing Data",
        "description": "Create a variable named 'x' and assign it the integer value 10. Then print it.",
        "objectives": ["Define a variable.", "Assign an integer.", "Print the variable."],
        "constraints": ["Variable name must be 'x'."],
        "test_cases": ["x should be 10"],
        "validator": validate_variables
    },
    "lists_intro": {
        "title": "Lists Introduction",
        "problem": "Shopping List",
        "description": "Create a list named 'fruits' containing 'apple', 'banana', and 'cherry'. Print the second item.",
        "objectives": ["Define a list with strings.", "Access list items by index."],
        "constraints": ["List name: `fruits`", "Use 0-based indexing."],
        "test_cases": ["fruits[1] should be 'banana'"],
        "validator": validate_lists
    },
    "loops_basics": {
        "title": "Loops (For)",
        "problem": "Iterating Items",
        "description": "Write a for loop that prints each item in the 'fruits' list.",
        "objectives": ["Use a `for` loop.", "Iterate over a list."],
        "constraints": ["Use `for item in list:` syntax."],
        "test_cases": ["Should print all 3 fruits."],
        "validator": validate_loops
    },
    "control_flow": {
        "title": "Control Flow",
        "problem": "Even or Odd",
        "description": "Write a function `check_even` that takes a number and returns True if even, False if odd.",
        "objectives": ["Use if/else statements.", "Use the modulo operator %."],
        "constraints": ["Function name: `check_even`."],
        "test_cases": ["check_even(2) -> True", "check_even(3) -> False"],
        "validator": None
    },

    # --- INTERMEDIATE ---
    "functions_1": {
        "title": "Functions",
        "problem": "Reusable Logic",
        "description": "Create a function `add` that takes two arguments and returns their sum.",
        "objectives": ["Define a function with arguments.", "Return a value."],
        "constraints": ["Function name: `add`"],
        "test_cases": ["add(2, 3) -> 5"],
        "validator": validate_functions
    },
    "dictionaries_sets": {
        "title": "Dictionaries",
        "problem": "Key-Value Stores",
        "description": "Create a dictionary `user` with keys 'name' (string) and 'age' (int).",
        "objectives": ["Define a dictionary.", "Use correct key-value syntax."],
        "constraints": ["Variable name: `user`"],
        "test_cases": ["user['name'] should be a string."],
        "validator": None
    },
    "file_io": {
        "title": "File I/O",
        "problem": "Reading Files",
        "description": "Write a function `read_data` that opens 'data.txt' and returns its content.",
        "objectives": ["Use `open()`.", "Use context manager `with`.", "Read file content."],
        "constraints": ["Use `with open(...)` pattern."],
        "test_cases": ["Should return file string."],
        "validator": None
    },
    "error_handling": {
        "title": "Error Handling",
        "problem": "Safe Division",
        "description": "Write a function `safe_divide(a, b)` that returns a/b but catches ZeroDivisionError and returns None.",
        "objectives": ["Use try/except block.", "Catch specific exception."],
        "constraints": ["Handle ZeroDivisionError."],
        "test_cases": ["safe_divide(10, 0) -> None"],
        "validator": None
    },
    "oop_basics": {
        "title": "OOP Basics",
        "problem": "Classes and Objects",
        "description": "Create a class `Dog` with a method `bark` that prints 'Woof!'.",
        "objectives": ["Define a class.", "Define a method."],
        "constraints": ["Class name: `Dog`"],
        "test_cases": ["Dog().bark() prints 'Woof!'"],
        "validator": None
    },

    # --- ADVANCED PYTHON ---
    "decorators_1": {
        "title": "Decorators",
        "problem": "Logging Decorator",
        "description": "Create a decorator `log_call` that prints 'Calling function...' before executing the wrapped function.",
        "objectives": ["Define a decorator function.", "Return a wrapper function."],
        "constraints": ["Use `@log_call` syntax."],
        "test_cases": ["Decorated function prints log message."],
        "validator": None
    },
    "generators_yield": {
        "title": "Generators",
        "problem": "Custom Range",
        "description": "Create a generator function `my_range(n)` that yields numbers from 0 to n-1.",
        "objectives": ["Use the `yield` keyword.", "Create an iterator."],
        "constraints": ["Must be a generator, not a list."],
        "test_cases": ["list(my_range(3)) -> [0, 1, 2]"],
        "validator": None
    },
    "context_managers": {
        "title": "Context Managers",
        "problem": "Timer Context",
        "description": "Create a class `Timer` that prints execution time upon exiting a `with` block.",
        "objectives": ["Implement `__enter__`.", "Implement `__exit__`."],
        "constraints": ["Use with `with Timer(): ...`"],
        "test_cases": ["Should print time elapsed."],
        "validator": None
    },

    # --- ARCHITECTURE (SOLID) ---
    "solid_1": {
        "title": "Level 1: SRP",
        "problem": "Design a User Management System",
        "description": "We need a system to handle User management. The system needs to save users to a database and also send them a welcome email.",
        "objectives": [
            "Define a User class that holds data.",
            "Ensure the User class does NOT handle database operations.",
            "Ensure the User class does NOT handle email notifications."
        ],
        "constraints": [
            "Use Python classes.",
            "Adhere strictly to SRP.",
            "No external database libraries needed."
        ],
        "test_cases": [
            "User('Alice', 'alice@example.com') should create a valid object.",
            "User.save() should NOT exist."
        ],
        "validator": validate_solid_1,
        "next_lesson": "solid_2"
    },
    "solid_2": {
        "title": "Level 2: OCP & DIP",
        "problem": "Decouple Persistence",
        "description": "Refactor the previous code to introduce a repository pattern for data access.",
        "objectives": [
            "Create a UserRepository class.",
            "Implement a save method in UserRepository."
        ],
        "constraints": [
            "User class should remain a pure data model.",
            "UserRepository should handle the logic of saving."
        ],
        "test_cases": [
            "repo = UserRepository()",
            "repo.save(user)"
        ],
        "validator": validate_solid_2,
        "next_lesson": None
    }
}

def get_initial_state(lesson_id="hello_world"):
    lesson = LESSONS.get(lesson_id, LESSONS["hello_world"])
    return {
        "lesson_id": lesson_id,
        "content": {
            "title": lesson["title"],
            "problem": lesson["problem"],
            "description": lesson["description"],
            "objectives": lesson["objectives"],
            "constraints": lesson["constraints"],
            "test_cases": lesson["test_cases"]
        }
    }

def get_guidance(lesson_id, code, cursor_pos):
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return {"message": "Lesson not found."}
    
    validator = lesson.get("validator")
    if validator:
        return validator(code)
    
    return {"type": "info", "message": "Keep going..."}
