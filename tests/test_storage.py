
import json

from utils.storage import load_data, save_data


def test_save_data(tmp_path):
    file_path = tmp_path / "users.json"

    data = [
        {
            "user_id": 1,
            "name": "Ivy",
            "email": "ivy@example.com"
        }
    ]

    save_data(file_path, data)

    assert file_path.exists()


def test_load_data(tmp_path):
    file_path = tmp_path / "users.json"

    data = [
        {
            "user_id": 1,
            "name": "Ivy",
            "email": "ivy@example.com"
        }
    ]

    with open(file_path, "w") as file:
        json.dump(data, file)

    result = load_data(file_path)

    assert result == data


def test_save_and_load_data(tmp_path):
    file_path = tmp_path / "users.json"

    data = [
        {"user_id": 1, "name": "Ivy"}
    ]

    save_data(file_path, data)

    result = load_data(file_path)

    assert result == data


def test_load_missing_file(tmp_path):
    file_path = tmp_path / "missing.json"

    result = load_data(file_path)

    assert result == []


def test_load_invalid_json(tmp_path):
    file_path = tmp_path / "invalid.json"

    with open(file_path, "w") as file:
        file.write("This is not valid JSON")

    result = load_data(file_path)

    assert result == []
