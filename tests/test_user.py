from models.user import User
from models.project import Project


def test_user_creation():
    """
    Test that a user object is created correctly.
    """

    user = User(
        "Alex",
        "alex@email.com"
    )


    assert user.name == "Alex"
    assert user.email == "alex@email.com"



def test_user_add_project():
    """
    Test user-project relationship.
    """

    user = User(
        "Alex",
        "alex@email.com"
    )


    project = Project(
        "CLI Tool",
        "Build a tracker",
        "2026-08-01"
    )


    user.add_project(project)


    assert len(user.projects) == 1
    assert user.projects[0].title == "CLI Tool"