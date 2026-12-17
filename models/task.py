
from utils.validators import validate_task_status


class Task:
    """Represent a task belonging to a project."""

    def __init__(self, task_id, title, status, assigned_to, project_id):
        """Initialize a task with its details."""
        if not title.strip():
            raise ValueError("Task title cannot be empty.")

        if not validate_task_status(status):
            raise ValueError("Invalid task status.")

        self.task_id = task_id
        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        self.project_id = project_id

    def update_status(self, new_status):
        """Update the task status after validation."""
        if not validate_task_status(new_status):
            raise ValueError("Invalid task status.")

        self.status = new_status

    def to_dict(self):
        """Convert the task object into a dictionary."""
        return {
            "task_id": self.task_id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
            "project_id": self.project_id
        }

    @classmethod
    def from_dict(cls, data):
        """Create a task object from a dictionary."""
        return cls(
            data["task_id"],
            data["title"],
            data["status"],
            data["assigned_to"],
            data["project_id"]
        )

    def __str__(self):
        """Return a readable representation of the task."""
        return (
            f"Task ID: {self.task_id}, "
            f"Title: {self.title}, "
            f"Status: {self.status}, "
            f"Assigned To: {self.assigned_to}, "
            f"Project ID: {self.project_id}"
        )
