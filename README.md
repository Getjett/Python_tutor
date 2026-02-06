# Python Teaching Platform (SOLID Principles)

This is a prototype of an interactive coding platform designed to teach advanced concepts like SOLID principles through guided practice.

## Features
- **Interactive Mentor**: A continuously running guidance system that analyzes your code as you type.
- **Socratic Method**: Instead of giving answers, it asks questions ("What should we do?", "Does this violate SRP?").
- **Curriculum**: Starts with basic class design and moves to advanced patterns.

## Setup & Run

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Server**:
    ```bash
    python -m uvicorn app.main:app --reload
    ```

3.  **Start Learning**:
    Open your browser to [http://127.0.0.1:8000](http://127.0.0.1:8000).

## Project Structure
- `app/main.py`: The backend API.
- `app/curriculum.py`: The brain of the mentor. Contains the lessons and code analysis logic.
- `app/templates/index.html`: The frontend coding environment.
