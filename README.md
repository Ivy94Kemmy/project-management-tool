
# Project Management Tool

A Python command-line application for managing users, projects, and tasks. The application uses object-oriented programming, JSON file storage, and Rich for formatted terminal output.

## Features

### User Management
- Add users.
- View all users.
- View a user by ID.
- Update user details.
- Delete users.
- Validate email addresses.
- Prevent duplicate email addresses.

### Project Management
- Create projects and assign them to users.
- View all projects.
- View a project by ID.
- Update project details.
- Delete projects.
- Validate due dates.
- Prevent deletion of projects that contain tasks.

### Task Management
- Create tasks within projects.
- Assign tasks to users.
- View all tasks.
- View a task by ID.
- Update task details.
- Track task status.
- Mark tasks as completed.
- Delete tasks.

### Data Storage
- Store users, projects, and tasks in JSON files.
- Load and save application data.
- Handle missing or invalid JSON files.

### Testing
- Automated tests using pytest.
- Tests for users, projects, tasks, storage, and CLI commands.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON
- Argparse
- Rich
- Pytest

## Project Structure

```text
project-management-tool/
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
├── models/
├── services/
├── tests/
├── utils/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate into the project

```bash
cd project-management-tool
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run commands from the project root directory.

### User Commands

Add a user:

```bash
python main.py add-user --name "Ivy" --email "ivy@example.com"
```

List users:

```bash
python main.py list-users
```

View a user:

```bash
python main.py view-user --user-id 1
```

Update a user:

```bash
python main.py update-user --user-id 1 --name "Ivy Kemunto"
```

Delete a user:

```bash
python main.py delete-user --user-id 1
```

### Project Commands

Add a project:

```bash
python main.py add-project --user 1 --title "Website" --description "Build a website" --due-date "2026-12-30"
```

List projects:

```bash
python main.py list-projects
```

View a project:

```bash
python main.py view-project --project-id 1
```

### Task Commands

Add a task:

```bash
python main.py add-task --project 1 --title "Create homepage" --assigned-to 1
```

List tasks:

```bash
python main.py list-tasks
```

Update a task:

```bash
python main.py update-task --task-id 1 --status "In Progress"
```

Complete a task:

```bash
python main.py complete-task --task-id 1
```

Delete a task:

```bash
python main.py delete-task --task-id 1
```

## Running Tests

Run all automated tests:

```bash
pytest -v
```

Run tests with a shorter report:

```bash
pytest --tb=short
```

## Task Status Options

- Pending
- In Progress
- Completed

## Data Relationships

- One user can own multiple projects.
- One project can contain multiple tasks.
- Tasks can be assigned to users.

## Author

Ivy Kemunto
