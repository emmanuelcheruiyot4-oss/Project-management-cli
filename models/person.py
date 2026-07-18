class Person:
    """
    Base class representing a person.
    """

    person_count = 0


    def __init__(self, name):
        """
        Initialize a person.
        """

        self._name = name

        Person.person_count += 1



    @property
    def name(self):
        """
        Get person's name.
        """

        return self._name



    @name.setter
    def name(self, value):
        """
        Update person's name.
        """

        self._name = value



    def __str__(self):
        return f"Person: {self.name}"