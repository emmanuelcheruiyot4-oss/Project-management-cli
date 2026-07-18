import logging

from cli.parser import create_parser

from cli.commands import (
    add_user,
    list_users,

    add_project,
    list_projects,
    search_projects,
    user_projects,

    add_task,
    list_tasks,
    complete_task
)

from utils.storage import initialize_database
from utils.logger import setup_logger



def main():
    """
    Main application entry point.
    """


    setup_logger()


    logging.info(
        "Application started"
    )


    initialize_database()


    parser = create_parser()


    args = parser.parse_args()



    if args.command == "add-user":

        add_user(args)



    elif args.command == "list-users":

        list_users(args)



    elif args.command == "add-project":

        add_project(args)



    elif args.command == "list-projects":

        list_projects(args)



    elif args.command == "search-projects":

        search_projects(args)



    elif args.command == "user-projects":

        user_projects(args)



    elif args.command == "add-task":

        add_task(args)



    elif args.command == "list-tasks":

        list_tasks(args)



    elif args.command == "complete-task":

        complete_task(args)



    else:

        parser.print_help()



    logging.info(
        "Application finished"
    )



if __name__ == "__main__":

    main()