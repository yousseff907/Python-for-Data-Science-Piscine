import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """Return a random string of 15 lowercase letters."""
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """Represent a student with a generated login and id."""

    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False)

    def __post_init__(self):
        """Create the login and the id once name and surname are set."""
        self.login = self.name[0].upper() + self.surname
        self.id = generate_id()
