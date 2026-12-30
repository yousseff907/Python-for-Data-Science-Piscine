from S1E9 import Character


class Baratheon(Character):
    """Representing the Baratheon family."""

    def __init__(self, first_name, is_alive=True,
                 eyes="brown", hairs="dark"):
        """Create a Baratheon with a name, health state and family traits."""
        super().__init__(first_name, is_alive)
        self.family_name = __class__.__name__
        self.eyes = eyes
        self.hairs = hairs

    def __repr__(self):
        """Return the family name, eyes and hairs as a string."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __str__(self):
        """Return the same string as __repr__."""
        return self.__repr__()

    def die(self):
        """Change the health state of the character from True to False."""
        self.is_alive = False


class Lannister(Character):
    """Representing the Lannister family."""

    def __init__(self, first_name, is_alive=True,
                 eyes="blue", hairs="light"):
        """Create a Lannister with a name, health state and family traits."""
        super().__init__(first_name, is_alive)
        self.family_name = __class__.__name__
        self.eyes = eyes
        self.hairs = hairs

    def __repr__(self):
        """Return the family name, eyes and hairs as a string."""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"

    def __str__(self):
        """Return the same string as __repr__."""
        return self.__repr__()

    def die(self):
        """Change the health state of the character from True to False."""
        self.is_alive = False

    @classmethod
    def create_lannister(cls, first_name, is_alive=True,
                         eyes="blue", hairs="light"):
        """Create a Lannister and return it."""
        return cls(first_name, is_alive, eyes, hairs)
