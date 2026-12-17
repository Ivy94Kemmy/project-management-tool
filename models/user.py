
from models.person import Person
from utils.validators import validate_email


class User(Person):
    """Represent a system user who can own projects."""

    def __init__(self, user_id, name, email):
        """Initialize a user with an ID, name, and valid email."""
        if not name.strip():
            raise ValueError("Name cannot be empty.")

        if not validate_email(email):
            raise ValueError("Invalid email address.")

        super().__init__(name, email)
        self.user_id = user_id
        self.projects = []

    def add_project(self, project_id):
        """Add a project ID to the user's project list."""
        if project_id not in self.projects:
            self.projects.append(project_id)

    def to_dict(self):
        """Convert the user object into a dictionary."""
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email
        }

    @classmethod
    def from_dict(cls, data):
        """Create a user object from a dictionary."""
        return cls(
            data["user_id"],
            data["name"],
            data["email"]
        )

    def __str__(self):
        """Return a readable representation of the user."""
        return f"User ID: {self.user_id}, {super().__str__()}"
