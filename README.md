# StudyFlow — Student Planner

## Description
StudyFlow is a Flask web application that helps students organize assignments and study tasks in one place. Users can add, edit, delete, and track tasks, set due dates and priorities, and view a dashboard summary of their workload.

## Features
- Dashboard with total, pending, in-progress, and completed task counts
- Create tasks with title, subject, description, due date, and priority
- Edit and delete existing tasks
- Change task status: Pending, In Progress, or Completed
- SQLite database for persistent storage
- Input validation and user-friendly error messages
- Responsive layout for desktop and mobile screens

## Technologies
- Python 3.10+
- Flask
- SQLite (`sqlite3`, included with Python)
- HTML and CSS
- `unittest` for basic tests

## Installation
1. Clone or download this repository.
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
   On Windows:
   ```bash
   .venv\\Scripts\\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run
```bash
python app.py
```
Open the local address shown in the terminal (usually http://127.0.0.1:5000).

The SQLite database is created automatically the first time the application runs.

## Run Tests
```bash
python -m unittest discover -s tests -v
```

## Project Structure
```text
student_planner/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   └── edit.html
├── static/
│   └── style.css
└── tests/
    └── test_app.py
```

## Main Python Concepts Demonstrated
- Functions and modules for separating application and database logic
- Dictionaries and lists through Flask request/form handling and template rendering
- Conditional statements and loops in routes and templates
- SQLite CRUD operations (Create, Read, Update, Delete)
- Exception-safe input validation and `try/except` for date parsing
- Automated tests using `unittest`
- Flask routing and HTTP GET/POST methods

## Notes
This is an educational student project. For public deployment, configure a strong secret key using an environment variable, disable debug mode, and add authentication if multiple users will use the application.
