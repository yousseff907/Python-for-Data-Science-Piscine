from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Representing the King, a Baratheon with Lannister blood."""

    def set_eyes(self, color):
        """Set the color of the King's eyes."""
        if color is not None:
            self.__dict__["eyes"] = color

    def get_eyes(self):
        """Return the color of the King's eyes."""
        return self.__dict__["eyes"]

    def set_hairs(self, color):
        """Set the color of the King's hairs."""
        if color is not None:
            self.__dict__["hairs"] = color

    def get_hairs(self):
        """Return the color of the King's hairs."""
        return self.__dict__["hairs"]

    eyes = property(get_eyes, set_eyes)
    hairs = property(get_hairs, set_hairs)
