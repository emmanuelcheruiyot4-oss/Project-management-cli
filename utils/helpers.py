from datetime import datetime


def validate_date(date_value):
    """
    Checks whether a date is valid.

    Args:
        date_value (str):
            Date in YYYY-MM-DD format.

    Returns:
        bool
    """

    try:

        datetime.strptime(
            date_value,
            "%Y-%m-%d"
        )

        return True


    except ValueError:

        return False



def find_by_id(items, item_id):
    """
    Finds an object dictionary by ID.

    Args:
        items (list):
            List of dictionaries.

        item_id (int):
            Object ID.

    Returns:
        dict or None
    """

    for item in items:

        if item["id"] == item_id:
            return item


    return None