from models.person import Person


class User(Person):
    """
    User class inheriting from Person.
    """

    user_count = 0


    def __init__(self, name, email):

        super().__init__(name)

        self._email = email

        self.projects = []

        User.user_count += 1



    @property
    def email(self):
        """
        Returns user email.
        """

        return self._email



    @email.setter
    def email(self, value):
        """
        Updates email.
        """

        self._email = value



    def add_project(self, project):
        """
        Assign project to user.
        """

        self.projects.append(project)



    def __str__(self):

        return f"{self.name} - {self.email}"