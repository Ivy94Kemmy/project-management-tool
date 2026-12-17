
import os

from models.project import Project
from utils.storage import load_data, save_data
from services.user_service import UserService
from utils.validators import validate_date


DATA_FILE = os.path.join("data", "projects.json")
TASK_FILE = os.path.join("data", "tasks.json")


class ProjectService:
    """Handle project creation, retrieval, updating, and deletion."""

    def __init__(self, file_path=DATA_FILE, user_service=None,
                 task_file=TASK_FILE):
        """Initialize the project service."""
        self.file_path = file_path
        self.user_service = user_service or UserService()
        self.task_file = task_file

    def get_all_projects(self):
        """Return all projects as Project objects."""
        projects_data = load_data(self.file_path)
        return [Project.from_dict(project) for project in projects_data]

    def get_project_by_id(self, project_id):
        """Find a project using its ID."""
        for project in self.get_all_projects():
            if project.project_id == project_id:
                return project
        return None

    def add_project(self, title, description, due_date, user_id):
        """Create and save a project for an existing user."""
        if not self.user_service.get_user_by_id(user_id):
            raise ValueError("Project owner does not exist.")

        projects = self.get_all_projects()

        new_id = max(
            (project.project_id for project in projects),
            default=0
        ) + 1

        project = Project(
            new_id, title, description, due_date, user_id
        )

        projects.append(project)

        save_data(
            self.file_path,
            [item.to_dict() for item in projects]
        )

        return project

    def update_project(
        self, project_id, title=None, description=None, due_date=None
    ):
        """Update the details of an existing project."""
        projects = self.get_all_projects()

        for project in projects:
            if project.project_id == project_id:

                if title is not None:
                    if not title.strip():
                        raise ValueError("Project title cannot be empty.")
                    project.title = title

                if description is not None:
                    project.description = description

                if due_date is not None:
                    if not validate_date(due_date):
                        raise ValueError("Invalid due date.")
                    project.due_date = due_date

                save_data(
                    self.file_path,
                    [item.to_dict() for item in projects]
                )

                return project

        raise ValueError("Project not found.")

    def delete_project(self, project_id):
        """Delete a project only if it has no tasks."""
        from services.task_service import TaskService

        project = self.get_project_by_id(project_id)

        if not project:
            raise ValueError("Project not found.")

        tasks = TaskService(file_path=self.task_file).get_all_tasks()

        if any(task.project_id == project_id for task in tasks):
            raise ValueError(
                "Cannot delete project. This project still contains tasks."
            )

        projects = self.get_all_projects()

        updated_projects = [
            item for item in projects
            if item.project_id != project_id
        ]

        save_data(
            self.file_path,
            [item.to_dict() for item in updated_projects]
        )

        return True

