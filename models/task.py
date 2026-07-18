class Task:
    """
    Represents a project task.
    """


    task_count = 0


    def __init__(
        self,
        title,
        assigned_to
    ):

        self._title = title

        self.status = "Pending"

        self.assigned_to = assigned_to


        Task.task_count += 1



    @property
    def title(self):

        return self._title



    @title.setter
    def title(self, value):

        self._title = value



    def complete(self):

        self.status = "Completed"



    def __str__(self):

        return (
            f"{self.title} - "
            f"{self.status}"
        )