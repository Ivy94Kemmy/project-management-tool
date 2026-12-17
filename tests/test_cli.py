
import subprocess
import sys


def run_command(*args):
    return subprocess.run(
        [sys.executable, "main.py", *args],
        capture_output=True,
        text=True
    )


def test_cli_help():
    result = run_command("--help")

    assert result.returncode == 0
    assert "Project Management Tool" in result.stdout


def test_cli_lists_user_commands():
    result = run_command("--help")

    assert "add-user" in result.stdout
    assert "list-users" in result.stdout
    assert "delete-user" in result.stdout


def test_cli_lists_project_commands():
    result = run_command("--help")

    assert "add-project" in result.stdout
    assert "list-projects" in result.stdout
    assert "delete-project" in result.stdout


def test_cli_lists_task_commands():
    result = run_command("--help")

    assert "add-task" in result.stdout
    assert "list-tasks" in result.stdout
    assert "complete-task" in result.stdout


def test_cli_rejects_unknown_command():
    result = run_command("unknown-command")

    assert result.returncode != 0
    assert "invalid choice" in result.stderr
