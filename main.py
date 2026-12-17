
import argparse

from rich.console import Console
from rich.table import Table

from services.user_service import UserService
from services.project_service import ProjectService
from services.task_service import TaskService


# Initialize Rich and services
console = Console()

user_service = UserService()
project_service = ProjectService()
task_service = TaskService()


# -------------------- USER COMMANDS --------------------

def add_user(args):
    """Add a new user."""
    try:
        user = user_service.add_user(args.name, args.email)
        console.print(f"[green]User added successfully![/green]\n{user}")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def list_users(args):
    """Display all users."""
    users = user_service.get_all_users()

    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    table = Table(title="Users")

    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email", style="magenta")

    for user in users:
        table.add_row(
            str(user.user_id),
            user.name,
            user.email
        )

    console.print(table)


def view_user(args):
    """Display one user."""
    user = user_service.get_user_by_id(args.user_id)

    if user:
        console.print(user)
    else:
        console.print("[red]User not found.[/red]")


def update_user(args):
    """Update a user's details."""
    try:
        user = user_service.update_user(
            args.user_id,
            name=args.name,
            email=args.email
        )
        console.print(f"[green]User updated![/green]\n{user}")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def delete_user(args):
    """Delete a user."""
    try:
        user_service.delete_user(args.user_id)
        console.print("[green]User deleted successfully![/green]")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


# -------------------- PROJECT COMMANDS --------------------

def add_project(args):
    """Add a project."""
    try:
        project = project_service.add_project(
            args.title,
            args.description,
            args.due_date,
            args.user
        )
        console.print(
            f"[green]Project added successfully![/green]\n{project}"
        )
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def list_projects(args):
    """Display all projects."""
    projects = project_service.get_all_projects()

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title="Projects")

    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Description")
    table.add_column("Due Date", style="magenta")
    table.add_column("Owner ID")

    for project in projects:
        table.add_row(
            str(project.project_id),
            project.title,
            project.description,
            project.due_date,
            str(project.user_id)
        )

    console.print(table)


def view_project(args):
    """Display one project."""
    project = project_service.get_project_by_id(args.project_id)

    if project:
        console.print(project)
    else:
        console.print("[red]Project not found.[/red]")


def update_project(args):
    """Update a project's details."""
    try:
        project = project_service.update_project(
            args.project_id,
            title=args.title,
            description=args.description,
            due_date=args.due_date
        )
        console.print(f"[green]Project updated![/green]\n{project}")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def delete_project(args):
    """Delete a project."""
    try:
        project_service.delete_project(args.project_id)
        console.print("[green]Project deleted successfully![/green]")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


# -------------------- TASK COMMANDS --------------------

def add_task(args):
    """Add a task to a project."""
    try:
        task = task_service.add_task(
            args.title,
            args.project,
            args.assigned_to
        )
        console.print(
            f"[green]Task added successfully![/green]\n{task}"
        )
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def list_tasks(args):
    """Display all tasks."""
    tasks = task_service.get_all_tasks()

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title="Tasks")

    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Status", style="yellow")
    table.add_column("Assigned To")
    table.add_column("Project ID")

    for task in tasks:
        table.add_row(
            str(task.task_id),
            task.title,
            task.status,
            str(task.assigned_to or "Unassigned"),
            str(task.project_id)
        )

    console.print(table)


def view_task(args):
    """Display one task."""
    task = task_service.get_task_by_id(args.task_id)

    if task:
        console.print(task)
    else:
        console.print("[red]Task not found.[/red]")


def update_task(args):
    """Update a task."""
    try:
        task = task_service.update_task(
            args.task_id,
            title=args.title,
            status=args.status,
            assigned_to=args.assigned_to
        )
        console.print(f"[green]Task updated![/green]\n{task}")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def complete_task(args):
    """Mark a task as completed."""
    try:
        task = task_service.update_task(
            args.task_id,
            status="Completed"
        )
        console.print(f"[green]Task completed![/green]\n{task}")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


def delete_task(args):
    """Delete a task."""
    try:
        task_service.delete_task(args.task_id)
        console.print("[green]Task deleted successfully![/green]")
    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")


# -------------------- MAIN CLI --------------------

def main():
    """Create and run the command-line interface."""

    parser = argparse.ArgumentParser(
        description="Project Management Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # USER COMMANDS

    add_user_parser = subparsers.add_parser(
        "add-user",
        help="Add a user"
    )
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    list_users_parser = subparsers.add_parser(
        "list-users",
        help="List all users"
    )
    list_users_parser.set_defaults(func=list_users)

    view_user_parser = subparsers.add_parser(
        "view-user",
        help="View a user"
    )
    view_user_parser.add_argument("--user-id", type=int, required=True)
    view_user_parser.set_defaults(func=view_user)

    update_user_parser = subparsers.add_parser(
        "update-user",
        help="Update a user"
    )
    update_user_parser.add_argument("--user-id", type=int, required=True)
    update_user_parser.add_argument("--name")
    update_user_parser.add_argument("--email")
    update_user_parser.set_defaults(func=update_user)

    delete_user_parser = subparsers.add_parser(
        "delete-user",
        help="Delete a user"
    )
    delete_user_parser.add_argument("--user-id", type=int, required=True)
    delete_user_parser.set_defaults(func=delete_user)

    # PROJECT COMMANDS

    add_project_parser = subparsers.add_parser(
        "add-project",
        help="Add a project"
    )
    add_project_parser.add_argument("--user", type=int, required=True)
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due-date", required=True)
    add_project_parser.set_defaults(func=add_project)

    list_projects_parser = subparsers.add_parser(
        "list-projects",
        help="List all projects"
    )
    list_projects_parser.set_defaults(func=list_projects)

    view_project_parser = subparsers.add_parser(
        "view-project",
        help="View a project"
    )
    view_project_parser.add_argument(
        "--project-id", type=int, required=True
    )
    view_project_parser.set_defaults(func=view_project)

    update_project_parser = subparsers.add_parser(
        "update-project",
        help="Update a project"
    )
    update_project_parser.add_argument(
        "--project-id", type=int, required=True
    )
    update_project_parser.add_argument("--title")
    update_project_parser.add_argument("--description")
    update_project_parser.add_argument("--due-date")
    update_project_parser.set_defaults(func=update_project)

    delete_project_parser = subparsers.add_parser(
        "delete-project",
        help="Delete a project"
    )
    delete_project_parser.add_argument(
        "--project-id", type=int, required=True
    )
    delete_project_parser.set_defaults(func=delete_project)

    # TASK COMMANDS

    add_task_parser = subparsers.add_parser(
        "add-task",
        help="Add a task"
    )
    add_task_parser.add_argument("--project", type=int, required=True)
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--assigned-to", type=int)
    add_task_parser.set_defaults(func=add_task)

    list_tasks_parser = subparsers.add_parser(
        "list-tasks",
        help="List all tasks"
    )
    list_tasks_parser.set_defaults(func=list_tasks)

    view_task_parser = subparsers.add_parser(
        "view-task",
        help="View a task"
    )
    view_task_parser.add_argument("--task-id", type=int, required=True)
    view_task_parser.set_defaults(func=view_task)

    update_task_parser = subparsers.add_parser(
        "update-task",
        help="Update a task"
    )
    update_task_parser.add_argument("--task-id", type=int, required=True)
    update_task_parser.add_argument("--title")
    update_task_parser.add_argument(
        "--status",
        choices=["Pending", "In Progress", "Completed"]
    )
    update_task_parser.add_argument("--assigned-to", type=int)
    update_task_parser.set_defaults(func=update_task)

    complete_task_parser = subparsers.add_parser(
        "complete-task",
        help="Complete a task"
    )
    complete_task_parser.add_argument("--task-id", type=int, required=True)
    complete_task_parser.set_defaults(func=complete_task)

    delete_task_parser = subparsers.add_parser(
        "delete-task",
        help="Delete a task"
    )
    delete_task_parser.add_argument("--task-id", type=int, required=True)
    delete_task_parser.set_defaults(func=delete_task)

    # Execute selected command
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
