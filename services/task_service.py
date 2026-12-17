
import os

from models.task import Task
from utils.storage import load_data, save_data
from services.project_service import ProjectService
from services.user_service import UserService


DATA_FILE = os.path.join("data", "tasks.json")


class TaskService:
    """Handle task creation, retrieval, updating, and deletion."""

    def __init__(
        self,
        file_path=DATA_FILE,
        project_service=None,
        user_service=None
    ):
        """Initialize the task service."""
        self.file_path = file_path
        self.project_service = project_service or ProjectService()
        self.user_service = user_service or UserService()

    def get_all_tasks(self):
        """Return all tasks as Task objects."""
        tasks_data = load_data(self.file_path)
        return [Task.from_dict(task) for task in tasks_data]

    def get_task_by_id(self, task_id):
        """Find a task using its ID."""
        for task in self.get_all_tasks():
            if task.task_id == task_id:
                return task
        return None

    def add_task(self, title, project_id, assigned_to=None):
        """Create and save a task for an existing project."""
        if not self.project_service.get_project_by_id(project_id):
            raise ValueError("Project does not exist.")

        if assigned_to is not None:
            if not self.user_service.get_user_by_id(assigned_to):
                raise ValueError("Assigned user does not exist.")

        tasks = self.get_all_tasks()

        new_id = max(
            (task.task_id for task in tasks),
            default=0
        ) + 1

        task = Task(
            new_id,
            title,
            "Pending",
            assigned_to,
            project_id
        )

        tasks.append(task)

        save_data(
            self.file_path,
            [item.to_dict() for item in tasks]
        )

        return task

    def update_task(self, task_id, title=None, status=None, assigned_to=None):
        """Update an existing task."""
        tasks = self.get_all_tasks()

        for task in tasks:
            if task.task_id == task_id:
                if title is not None:
                    if not title.strip():
                        raise ValueError("Task title cannot be empty.")
                    task.title = title

                if status is not None:
                    task.update_status(status)

                if assigned_to is not None:
                    if not self.user_service.get_user_by_id(assigned_to):
                        raise ValueError("Assigned user does not exist.")
                    task.assigned_to = assigned_to

                save_data(
                    self.file_path,
                    [item.to_dict() for item in tasks]
                )

                return task

        raise ValueError("Task not found.")

    def delete_task(self, task_id):
        """Delete a task using its ID."""
        tasks = self.get_all_tasks()

        updated_tasks = [
            task for task in tasks if task.task_id != task_id
        ]

        if len(updated_tasks) == len(tasks):
            raise ValueError("Task not found.")

        save_data(
            self.file_path,
            [task.to_dict() for task in updated_tasks]
        )

        return True
