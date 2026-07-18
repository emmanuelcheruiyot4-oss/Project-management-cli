import json
import os


# Location of the database file

DATABASE_FILE = "data/database.json"



def create_database():
    """
    Creates a new empty database file.
    """

    data = {

        "users": [],

        "projects": [],

        "tasks": []

    }


    os.makedirs(
        "data",
        exist_ok=True
    )


    with open(
        DATABASE_FILE,
        "w"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )


    return data




def load_data():
    """
    Loads data from the JSON database.

    Handles:
    - Missing database file
    - Corrupted JSON data
    """

    try:

        with open(
            DATABASE_FILE,
            "r"
        ) as file:

            data = json.load(file)



            # Make sure all sections exist

            if "users" not in data:

                data["users"] = []


            if "projects" not in data:

                data["projects"] = []


            if "tasks" not in data:

                data["tasks"] = []



            return data



    except FileNotFoundError:

        return create_database()



    except json.JSONDecodeError:

        print(
            "Database file corrupted. Creating a new database..."
        )

        return create_database()




def save_data(data):
    """
    Saves application data to JSON storage.
    """

    os.makedirs(
        "data",
        exist_ok=True
    )


    with open(
        DATABASE_FILE,
        "w"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )




def initialize_database():
    """
    Ensures the database exists before starting the application.
    """

    if not os.path.exists(
        DATABASE_FILE
    ):

        create_database()