
from utils.validators import validate_date


class Project:
    """Represent a project owned by a user."""

    def __init__(self, project_id, title, description, due_date, user_id):
        """Initialize a project with its details and owner."""
        if not title.strip():
            raise ValueError("Project title cannot be empty.")

        if not validate_date(due_date):
            raise ValueError("Due date must use YYYY-MM-DD format.")

        self.project_id = project_id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_id = user_id
        self.tasks = []

    def add_task(self, task_id):
        """Add a task ID to the project."""
        if task_id not in self.tasks:
            self.tasks.append(task_id)

    def to_dict(self):
        """Convert the project object into a dictionary."""
        return {
            "project_id": self.project_id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_id": self.user_id
        }

    @classmethod
    def from_dict(cls, data):
        """Create a project object from a dictionary."""
        return cls(
            data["project_id"],
            data["title"],
            data["description"],
            data["due_date"],
            data["user_id"]
        )

    def __str__(self):
        """Return a readable representation of the project."""
        return (
            f"Project ID: {self.project_id}, "
            f"Title: {self.title}, "
            f"Due Date: {self.due_date}, "
            f"Owner ID: {self.user_id}"
        )
