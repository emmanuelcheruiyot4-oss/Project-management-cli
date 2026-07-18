from rich.console import Console
from rich.table import Table

from utils.storage import load_data, save_data
from utils.helpers import find_by_id


console = Console()



# =========================
# USERS
# =========================


def add_user(args):
    """
    Creates a new user.
    """

    data = load_data()


    user = {

        "id":
        len(data["users"]) + 1,

        "name":
        args.name,

        "email":
        args.email,

        "projects":
        []

    }


    data["users"].append(user)


    save_data(data)


    console.print(
        "[green]User created successfully[/green]"
    )




def list_users(args):
    """
    Displays users.
    """

    data = load_data()


    table = Table(
        title="Users"
    )


    table.add_column("ID")

    table.add_column("Name")

    table.add_column("Email")



    for user in data.get("users", []):

        table.add_row(

            str(user.get("id")),

            user.get("name"),

            user.get(
                "email",
                "No email"
            )

        )


    console.print(table)




# =========================
# PROJECTS
# =========================


def add_project(args):
    """
    Creates a project.
    """

    data = load_data()


    user = None


    for item in data["users"]:

        if item["name"] == args.user:

            user = item



    if not user:

        console.print(
            "[red]User not found[/red]"
        )

        return



    project = {

        "id":
        len(data["projects"]) + 1,

        "title":
        args.title,

        "description":
        args.description,

        "due_date":
        args.due_date,

        "tasks":
        []

    }


    data["projects"].append(project)


    user["projects"].append(
        project["id"]
    )


    save_data(data)


    console.print(
        "[green]Project created successfully[/green]"
    )




def list_projects(args):
    """
    Displays projects.
    """

    data = load_data()


    table = Table(
        title="Projects"
    )


    table.add_column("ID")

    table.add_column("Title")

    table.add_column("Due Date")



    for project in data["projects"]:

        table.add_row(

            str(project["id"]),

            project["title"],

            project["due_date"]

        )


    console.print(table)




def search_projects(args):
    """
    Searches projects by title.
    """

    data = load_data()


    keyword = args.keyword.lower()


    table = Table(
        title="Search Results"
    )


    table.add_column("Title")

    table.add_column("Description")


    found = False



    for project in data["projects"]:

        if keyword in project["title"].lower():

            found = True


            table.add_row(

                project["title"],

                project["description"]

            )


    if found:

        console.print(table)

    else:

        console.print(
            "[yellow]No projects found[/yellow]"
        )




def user_projects(args):
    """
    Displays projects belonging to a user.
    """

    data = load_data()


    user = None


    for item in data["users"]:

        if item["name"] == args.user:

            user = item



    if not user:

        console.print(
            "[red]User not found[/red]"
        )

        return



    table = Table(
        title=f"{args.user}'s Projects"
    )


    table.add_column("ID")

    table.add_column("Title")



    for project_id in user["projects"]:

        for project in data["projects"]:

            if project["id"] == project_id:

                table.add_row(

                    str(project["id"]),

                    project["title"]

                )


    console.print(table)




# =========================
# TASKS
# =========================


def add_task(args):
    """
    Creates a task.
    """

    data = load_data()


    project = None


    for item in data["projects"]:

        if item["title"] == args.project:

            project = item



    if not project:

        console.print(
            "[red]Project not found[/red]"
        )

        return



    task = {

        "id":
        len(data["tasks"]) + 1,

        "title":
        args.title,

        "status":
        "Pending",

        "assigned_to":
        args.assigned

    }



    data["tasks"].append(task)


    project["tasks"].append(
        task["id"]
    )


    save_data(data)


    console.print(
        "[green]Task added successfully[/green]"
    )




def list_tasks(args):
    """
    Displays tasks.
    """

    data = load_data()


    table = Table(
        title="Tasks"
    )


    table.add_column("ID")

    table.add_column("Title")

    table.add_column("Status")

    table.add_column("Assigned")



    for task in data["tasks"]:

        table.add_row(

            str(task["id"]),

            task["title"],

            task["status"],

            task["assigned_to"]

        )


    console.print(table)




def complete_task(args):
    """
    Completes a task.
    """

    data = load_data()


    task = find_by_id(
        data["tasks"],
        args.task_id
    )


    if not task:

        console.print(
            "[red]Task not found[/red]"
        )

        return



    task["status"] = "Completed"


    save_data(data)


    console.print(
        "[green]Task completed successfully[/green]"
    )