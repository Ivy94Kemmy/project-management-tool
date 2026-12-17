
import pytest

from services.user_service import UserService
from services.project_service import ProjectService
from services.task_service import TaskService


def create_services(tmp_path):
    user_service = UserService(tmp_path / "users.json")

    user = user_service.add_user(
        "Ivy",
        "ivy@example.com"
    )

    task_file = tmp_path / "tasks.json"

    project_service = ProjectService(
        tmp_path / "projects.json",
        user_service,
        task_file
    )

    project = project_service.add_project(
        "Website",
        "Build a website",
        "2026-12-30",
        user.user_id
    )

    task_service = TaskService(
        task_file,
        project_service,
        user_service
    )

    return user, project, task_service


def test_add_task(tmp_path):
    user, project, service = create_services(tmp_path)

    task = service.add_task(
        "Create homepage",
        project.project_id,
        user.user_id
    )

    assert task.task_id == 1
    assert task.title == "Create homepage"
    assert task.status == "Pending"


def test_get_task_by_id(tmp_path):
    user, project, service = create_services(tmp_path)

    service.add_task("Create homepage", project.project_id)

    task = service.get_task_by_id(1)

    assert task is not None
    assert task.title == "Create homepage"


def test_get_all_tasks(tmp_path):
    user, project, service = create_services(tmp_path)

    service.add_task("Create homepage", project.project_id)
    service.add_task("Create footer", project.project_id)

    assert len(service.get_all_tasks()) == 2


def test_update_task_title(tmp_path):
    user, project, service = create_services(tmp_path)

    service.add_task("Homepage", project.project_id)

    updated = service.update_task(
        1,
        title="Updated homepage"
    )

    assert updated.title == "Updated homepage"


def test_update_task_status(tmp_path):
    user, project, service = create_services(tmp_path)

    service.add_task("Homepage", project.project_id)

    updated = service.update_task(
        1,
        status="In Progress"
    )

    assert updated.status == "In Progress"


def test_complete_task(tmp_path):
    user, project, service = create_services(tmp_path)

    service.add_task("Homepage", project.project_id)

    completed = service.update_task(
        1,
        status="Completed"
    )

    assert completed.status == "Completed"


def test_reject_invalid_task_status(tmp_path):
    user, project, service = create_services(tmp_path)

    service.add_task("Homepage", project.project_id)

    with pytest.raises(ValueError):
        service.update_task(
            1,
            status="Invalid Status"
        )


def test_reject_nonexistent_project(tmp_path):
    user, project, service = create_services(tmp_path)

    with pytest.raises(ValueError):
        service.add_task(
            "Homepage",
            999
        )


def test_reject_nonexistent_assigned_user(tmp_path):
    user, project, service = create_services(tmp_path)

    with pytest.raises(ValueError):
        service.add_task(
            "Homepage",
            project.project_id,
            999
        )


def test_delete_task(tmp_path):
    user, project, service = create_services(tmp_path)

    service.add_task("Homepage", project.project_id)

    assert service.delete_task(1) is True
    assert service.get_all_tasks() == []


def test_reject_deleting_nonexistent_task(tmp_path):
    user, project, service = create_services(tmp_path)

    with pytest.raises(ValueError):
        service.delete_task(999)
