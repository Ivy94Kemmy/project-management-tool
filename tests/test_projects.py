
import pytest

from services.user_service import UserService
from services.project_service import ProjectService
from services.task_service import TaskService


def create_user(tmp_path):
    user_file = tmp_path / "users.json"
    user_service = UserService(user_file)

    return user_service.add_user(
        "Ivy",
        "ivy@example.com"
    )


def test_add_project(tmp_path):
    user = create_user(tmp_path)

    project_file = tmp_path / "projects.json"
    user_service = UserService(tmp_path / "users.json")

    service = ProjectService(
        project_file,
        user_service
    )

    project = service.add_project(
        "Website",
        "Build a website",
        "2026-12-30",
        user.user_id
    )

    assert project.project_id == 1
    assert project.title == "Website"
    assert project.user_id == user.user_id


def test_get_project_by_id(tmp_path):
    user = create_user(tmp_path)

    service = ProjectService(
        tmp_path / "projects.json",
        UserService(tmp_path / "users.json")
    )

    service.add_project(
        "Website",
        "Build a website",
        "2026-12-30",
        user.user_id
    )

    project = service.get_project_by_id(1)

    assert project is not None
    assert project.title == "Website"


def test_get_all_projects(tmp_path):
    user = create_user(tmp_path)

    service = ProjectService(
        tmp_path / "projects.json",
        UserService(tmp_path / "users.json")
    )

    service.add_project(
        "Website",
        "Build a website",
        "2026-12-30",
        user.user_id
    )

    service.add_project(
        "Mobile App",
        "Build an app",
        "2026-12-31",
        user.user_id
    )

    assert len(service.get_all_projects()) == 2


def test_update_project(tmp_path):
    user = create_user(tmp_path)

    service = ProjectService(
        tmp_path / "projects.json",
        UserService(tmp_path / "users.json")
    )

    service.add_project(
        "Website",
        "Build a website",
        "2026-12-30",
        user.user_id
    )

    updated = service.update_project(
        1,
        title="New Website"
    )

    assert updated.title == "New Website"


def test_reject_invalid_due_date(tmp_path):
    user = create_user(tmp_path)

    service = ProjectService(
        tmp_path / "projects.json",
        UserService(tmp_path / "users.json")
    )

    with pytest.raises(ValueError):
        service.add_project(
            "Website",
            "Build a website",
            "invalid-date",
            user.user_id
        )


def test_reject_nonexistent_user(tmp_path):
    service = ProjectService(
        tmp_path / "projects.json",
        UserService(tmp_path / "users.json")
    )

    with pytest.raises(ValueError):
        service.add_project(
            "Website",
            "Build a website",
            "2026-12-30",
            999
        )


def test_delete_project(tmp_path):
    user = create_user(tmp_path)

    service = ProjectService(
        tmp_path / "projects.json",
        UserService(tmp_path / "users.json"),
        tmp_path / "tasks.json"
    )

    service.add_project(
        "Website",
        "Build a website",
        "2026-12-30",
        user.user_id
    )

    assert service.delete_project(1) is True
    assert service.get_all_projects() == []


def test_reject_deleting_project_with_tasks(tmp_path):
    user = create_user(tmp_path)

    user_service = UserService(tmp_path / "users.json")

    project_service = ProjectService(
        tmp_path / "projects.json",
        user_service,
        tmp_path / "tasks.json"
    )

    project = project_service.add_project(
        "Website",
        "Build a website",
        "2026-12-30",
        user.user_id
    )

    task_service = TaskService(
        tmp_path / "tasks.json",
        project_service,
        user_service
    )

    task_service.add_task(
        "Create homepage",
        project.project_id
    )

    with pytest.raises(ValueError, match="still contains tasks"):
        project_service.delete_project(project.project_id)
