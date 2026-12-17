
import json
import pytest

from services.user_service import UserService


def test_add_user(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    user = service.add_user("Ivy", "ivy@example.com")

    assert user.user_id == 1
    assert user.name == "Ivy"
    assert user.email == "ivy@example.com"


def test_get_user_by_id(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    service.add_user("Ivy", "ivy@example.com")

    user = service.get_user_by_id(1)

    assert user is not None
    assert user.name == "Ivy"


def test_get_all_users(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    service.add_user("Ivy", "ivy@example.com")
    service.add_user("Jane", "jane@example.com")

    users = service.get_all_users()

    assert len(users) == 2


def test_update_user(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    service.add_user("Ivy", "ivy@example.com")

    updated_user = service.update_user(
        1,
        name="Ivy Kemunto"
    )

    assert updated_user.name == "Ivy Kemunto"


def test_reject_invalid_email(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    with pytest.raises(ValueError):
        service.add_user("Ivy", "invalid-email")


def test_reject_duplicate_email(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    service.add_user("Ivy", "ivy@example.com")

    with pytest.raises(ValueError):
        service.add_user("Jane", "ivy@example.com")


def test_delete_user(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    service.add_user("Ivy", "ivy@example.com")

    service.delete_user(1)

    assert service.get_all_users() == []


def test_user_data_is_saved(tmp_path):
    file_path = tmp_path / "users.json"
    service = UserService(file_path)

    service.add_user("Ivy", "ivy@example.com")

    with open(file_path, "r") as file:
        data = json.load(file)

    assert data[0]["name"] == "Ivy"
