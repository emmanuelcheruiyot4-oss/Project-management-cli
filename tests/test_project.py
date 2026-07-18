from models.project import Project
from models.task import Task



def test_project_creation():
    """
    Test project attributes.
    """

    project = Project(
        "Website",
        "Build website",
        "2026-09-01"
    )


    assert project.title == "Website"
    assert project.description == "Build website"



def test_project_add_task():
    """
    Test project-task relationship.
    """

    project = Project(
        "Website",
        "Build website",
        "2026-09-01"
    )


    task = Task(
        "Create homepage",
        "Alex"
    )


    project.add_task(task)


    assert len(project.tasks) == 1