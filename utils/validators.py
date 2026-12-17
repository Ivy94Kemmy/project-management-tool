
import re
from datetime import datetime


def validate_email(email):
    """Check whether an email address has a valid format."""
    pattern = r"^[\w.-]+@[\w.-]+\.\w+$"
    return bool(re.match(pattern, email))


def validate_date(date_string):
    """Check whether a date follows the YYYY-MM-DD format."""
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_task_status(status):
    """Check whether a task status is allowed."""
    valid_statuses = ["Pending", "In Progress", "Completed"]
    return status in valid_statuses
