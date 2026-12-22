# Student Planner

A command-line task planner for university students, written in Python.
It helps students keep track of their assignments by course, due date and priority, and shows how much of their work is done.

Built as a course project for **CSC 111 (Computer Programming I)** at **King Saud University**.

---

## Features

- **Add a task** with a title, course, due date and priority
- **Edit a task** (title, course, due date or priority)
- **Delete a task**
- **Find a task** by its ID
- **List all tasks**
- **Filter tasks by course** (not case-sensitive)
- **Filter tasks by priority** (High / Medium / Low)
- **Mark a task as completed**
- **View a summary**: total, pending and completed tasks, plus the completion percentage

### Input validation
The program never crashes on bad input:
- Empty titles and course names are rejected
- Due dates must follow the `DD/MM/YYYY` format
- Task IDs must be positive whole numbers
- Menu and priority choices are checked before they are used
- Each task gets a unique ID that is never repeated, even after deletions

---

## Concepts used

- **Functions** with parameters and return values (each feature is its own function)
- **Lists and dictionaries** (each task is stored as a dictionary inside a list)
- **Loops** (`while True` for input validation and the main menu, `for` loops for searching and filtering)
- **Conditionals** (`if / elif / else`)
- **String methods and slicing** (`strip()`, `lower()`, `isdigit()`, `date[3:5]`)
- **Formatted output** with f-strings

---

## How to run

Requires **Python 3**. No external libraries are needed.

```bash
python student_planner.py
```

Then choose an option from the menu (1 to 10).

---

## Sample run

```
STUDENT PLANNER
----------------------------------------
1. Add a task
2. Edit a task
3. Delete a task
4. Find a task by ID
5. List all tasks
6. List tasks by course
7. List tasks by priority
8. Mark a task as completed
9. View task summary
10. Exit
----------------------------------------
Enter your choice: 1
Task title: CSC111 Project
Course name: CSC111
Due date (DD/MM/YYYY): 14/11/2026
Priority (1=High, 2=Medium, 3=Low): 1
Task added successfully. Task ID: 1

Enter your choice: 9
--- Task Summary ---
Total tasks: 2
Pending tasks: 1
Completed tasks: 1
Completion percentage: 50.0%
```

---

## Team

- **Lana Albabtain**
- **Hoor Alshathri**

King Saud University, College of Computer and Information Sciences, Fall 2026
