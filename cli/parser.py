import argparse


def create_parser():
    """
    Creates the CLI parser and all commands.
    """

    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )


    subparsers = parser.add_subparsers(
        dest="command"
    )


    # --------------------
    # USER COMMANDS
    # --------------------

    add_user = subparsers.add_parser(
        "add-user",
        help="Create a user"
    )

    add_user.add_argument(
        "--name",
        required=True
    )

    add_user.add_argument(
        "--email",
        required=True
    )


    subparsers.add_parser(
        "list-users",
        help="Display users"
    )


    # --------------------
    # PROJECT COMMANDS
    # --------------------

    add_project = subparsers.add_parser(
        "add-project",
        help="Create project"
    )


    add_project.add_argument(
        "--user",
        required=True
    )


    add_project.add_argument(
        "--title",
        required=True
    )


    add_project.add_argument(
        "--description",
        required=True
    )


    add_project.add_argument(
        "--due-date",
        required=True
    )


    subparsers.add_parser(
        "list-projects",
        help="Display projects"
    )


    # Search projects

    search = subparsers.add_parser(
        "search-projects",
        help="Search projects"
    )


    search.add_argument(
        "--keyword",
        required=True
    )


    # User projects

    user_projects = subparsers.add_parser(
        "user-projects",
        help="View projects assigned to user"
    )


    user_projects.add_argument(
        "--user",
        required=True
    )


    # --------------------
    # TASK COMMANDS
    # --------------------

    add_task = subparsers.add_parser(
        "add-task",
        help="Create task"
    )


    add_task.add_argument(
        "--project",
        required=True
    )


    add_task.add_argument(
        "--title",
        required=True
    )


    add_task.add_argument(
        "--assigned",
        required=True
    )



    subparsers.add_parser(
        "list-tasks",
        help="Display tasks"
    )



    complete = subparsers.add_parser(
        "complete-task",
        help="Complete task"
    )


    complete.add_argument(
        "--task-id",
        required=True,
        type=int
    )


    return parser