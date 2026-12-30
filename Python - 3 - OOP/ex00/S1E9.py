from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class representing a character."""

    def __init__(self, first_name, is_alive=True):
        """Create a character with a first name and a health state."""
        self.first_name = first_name
        self.is_alive = is_alive

    @abstractmethod
    def die(self):
        """Change the health state of the character from True to False."""


class Stark(Character):
    """Concrete class representing a member of the Stark family."""

    def die(self):
        """Change the health state of the character from True to False."""
        self.is_alive = False
