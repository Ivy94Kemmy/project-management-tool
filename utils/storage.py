
import json
import os


def load_data(file_path):
    """Load data from a JSON file."""
    try:
        with open(file_path, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"Warning: {file_path} contains invalid JSON.")
        return []


def save_data(file_path, data):
    """Save data to a JSON file."""
    directory = os.path.dirname(file_path)

    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)
