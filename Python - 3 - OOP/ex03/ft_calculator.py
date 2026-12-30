class calculator:
    """Do calculations between a vector and a scalar."""

    def __init__(self, vector):
        """Store the vector, a list of numbers."""
        self.vector = vector

    def __add__(self, object) -> None:
        """Add the scalar to every element and print the vector."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """Multiply every element by the scalar and print the vector."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """Subtract the scalar from every element and print the vector."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """Divide every element by the scalar and print the vector.

        Prints an error and leaves the vector unchanged if it is 0.
        """
        try:
            self.vector = [x / object for x in self.vector]
            print(self.vector)
        except Exception as e:
            print(f"{type(e).__name__}: {e}")
