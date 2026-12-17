
import os

from models.user import User
from utils.storage import load_data, save_data
from utils.validators import validate_email


DATA_FILE = os.path.join("data", "users.json")


class UserService:
    """Handle user creation, retrieval, updating, and deletion."""

    def __init__(self, file_path=DATA_FILE):
        """Initialize the user service with a JSON file path."""
        self.file_path = file_path

    def get_all_users(self):
        """Return all users as User objects."""
        users_data = load_data(self.file_path)
        return [User.from_dict(user) for user in users_data]

    def get_user_by_id(self, user_id):
        """Find and return a user using their ID."""
        for user in self.get_all_users():
            if user.user_id == user_id:
                return user
        return None

    def add_user(self, name, email):
        """Create and save a new user."""
        users = self.get_all_users()

        if any(user.email.lower() == email.lower() for user in users):
            raise ValueError("A user with this email already exists.")

        new_id = max(
            (user.user_id for user in users),
            default=0
        ) + 1

        user = User(new_id, name, email)

        users.append(user)

        save_data(
            self.file_path,
            [item.to_dict() for item in users]
        )

        return user

    def update_user(self, user_id, name=None, email=None):
        """Update a user's name or email."""
        users = self.get_all_users()

        for user in users:
            if user.user_id == user_id:

                if name is not None:
                    if not name.strip():
                        raise ValueError("Name cannot be empty.")
                    user.name = name

                if email is not None:
                    if any(
                        other.user_id != user_id
                        and other.email.lower() == email.lower()
                        for other in users
                    ):
                        raise ValueError(
                            "A user with this email already exists."
                        )

                    if not validate_email(email):
                        raise ValueError("Invalid email address.")

                    user.email = email

                save_data(
                    self.file_path,
                    [item.to_dict() for item in users]
                )

                return user

        raise ValueError("User not found.")

    def delete_user(self, user_id):
        """Delete a user only if they have no projects or assigned tasks."""
        from services.project_service import ProjectService
        from services.task_service import TaskService

        user = self.get_user_by_id(user_id)

        if not user:
            raise ValueError("User not found.")

        projects = ProjectService().get_all_projects()

        if any(project.user_id == user_id for project in projects):
            raise ValueError(
                "Cannot delete user. This user still owns projects."
            )

        tasks = TaskService().get_all_tasks()

        if any(task.assigned_to == user_id for task in tasks):
            raise ValueError(
                "Cannot delete user. This user is assigned to tasks."
            )

        users = self.get_all_users()

        updated_users = [
            item for item in users if item.user_id != user_id
        ]

        save_data(
            self.file_path,
            [item.to_dict() for item in updated_users]
        )

        return True
