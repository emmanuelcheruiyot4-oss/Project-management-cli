class Project:
    """
    Represents a project.
    """


    project_count = 0


    def __init__(
        self,
        title,
        description,
        due_date
    ):

        self._title = title

        self.description = description

        self.due_date = due_date

        self.tasks = []


        Project.project_count += 1



    @property
    def title(self):

        return self._title



    @title.setter
    def title(self, value):

        self._title = value



    def add_task(self, task):
        """
        Adds a task to project.
        """

        self.tasks.append(task)



    def __str__(self):

        return (
            f"{self.title} "
            f"(Due: {self.due_date})"
        )