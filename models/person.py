
class Person:
    """Represent a person with a name and email address."""

    def __init__(self, name, email):
        """Initialize a person's basic information."""
        self.name = name
        self.email = email

    def __str__(self):
        """Return a readable representation of the person."""
        return f"Name: {self.name}, Email: {self.email}"
