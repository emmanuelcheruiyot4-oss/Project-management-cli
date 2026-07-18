from models.task import Task



def test_task_status():

    task = Task(
        "Create API",
        "Alex"
    )


    assert task.status == "Pending"



def test_complete_task():

    task = Task(
        "Create API",
        "Alex"
    )


    task.complete()


    assert task.status == "Completed"