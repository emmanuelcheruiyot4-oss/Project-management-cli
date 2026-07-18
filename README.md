# Python Project Management CLI Tool

## Overview

The Python Project Management CLI Tool is a command-line application that helps administrators manage:

- Users
- Projects
- Tasks

The application allows users to:

- Create users
- Create projects and assign them to users
- Add tasks to projects
- Mark tasks as completed
- Save data permanently using JSON files

The project uses:

- Python OOP (Classes and Objects)
- argparse for CLI commands
- JSON file storage
- Rich package for better terminal output
- Pytest for testing


---

# Project Structure

```
Project management cli/

│
├── main.py                 # Program entry point
├── requirements.txt        # Required packages
├── README.md
│
├── cli/
│   ├── parser.py           # CLI commands
│   └── commands.py         # Command functions
│
├── models/
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── utils/
│   ├── storage.py          # JSON saving/loading
│   ├── logger.py
│   └── helpers.py
│
├── data/
│   └── database.json       # Stored data
│
└── tests/
    ├── test_user.py
    ├── test_project.py
    ├── test_task.py
    └── test_cli.py

```


---

# Installation

## 1. Open the project folder

Example:

```bash
cd "Project management cli"
```


---

## 2. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```


Linux/Mac:

```bash
python3 -m venv venv

source venv/bin/activate
```


---

## 3. Install required packages

Run:

```bash
pip install -r requirements.txt
```


Required packages:

```
rich
pytest
python-dateutil
```


---

# Running the Program

Start the CLI:

```bash
python main.py --help
```

This will display all available commands.


---

# Using the CLI


## 1. Add a User

Command:

```bash
python main.py add-user --name "Alex" --email "alex@email.com"
```


Example output:

```
User created successfully
```


---

## 2. View Users

Command:

```bash
python main.py list-users
```


Example output:

```
ID   Name    Email
1    Alex    alex@email.com
```


---

## 3. Add a Project

Command:

```bash
python main.py add-project \
--user "Alex" \
--title "CLI Tool" \
--description "Build project tracker" \
--due-date "2026-08-01"
```


Example output:

```
Project created successfully
```


---

## 4. View Projects

Command:

```bash
python main.py list-projects
```


---

## 5. Add a Task

Command:

```bash
python main.py add-task \
--project "CLI Tool" \
--title "Implement add-task" \
--assigned "Alex"
```


Example output:

```
Task added successfully
```


---

## 6. View Tasks

Command:

```bash
python main.py list-tasks
```


---

## 7. Complete a Task

Command:

```bash
python main.py complete-task --task-id 1
```


Example output:

```
Task completed successfully
```


---

# Data Storage

All information is saved automatically in:

```
data/database.json
```

The file stores:

- Users
- Projects
- Tasks


Example:

```json
{
    "users": [],
    "projects": [],
    "tasks": []
}
```


---

# Testing

The project includes automated tests.

Run:

```bash
pytest
```


Tests check:

- User creation
- Project creation
- Task creation
- Task completion
- JSON storage
- CLI commands


Successful result:

```
All tests passed
```


---

# Debugging

The application uses logging.

Log file:

```
logs/app.log
```

The log records:

- Application startup
- Data saving
- Errors
- Important actions


---

# Error Handling

The program handles:

- Missing database files
- Invalid JSON data
- Incorrect commands
- Missing users or projects


Example:

If a project is assigned to a user that does not exist:

```
User not found
```


---

# Features

The application supports:

✅ User management  
✅ Project management  
✅ Task management  
✅ JSON persistence  
✅ CLI commands  
✅ Object-oriented design  
✅ Automated testing  


---

# Known Issues

- Data is stored locally only.
- No login system.
- No graphical interface.
- JSON storage is not suitable for very large systems.


---

# Future Improvements

Possible improvements:

- Add a database system
- Add user authentication
- Add project searching
- Add task priorities
- Add a web interface


---

# Author
Created by Emmanuel Cheruiyot