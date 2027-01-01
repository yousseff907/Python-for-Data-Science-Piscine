def square(x: int | float) -> int | float:
    """Return x multiplied by itself."""
    return x ** 2


def pow(x: int | float) -> int | float:
    """Return x to the power of itself."""
    return x ** x


def outer(x: int | float, function) -> object:
    """Return a function that applies function to x, then to each result."""
    count = 0

    def inner() -> float:
        """Apply function to the last result, save it and return it.

        Prints the error and returns None if the calculation fails.
        """
        nonlocal x, count
        try:
            x = function(x)
            count += 1
            return x
        except Exception as e:
            print(f"{type(e).__name__}: {e}")
            return None

    return inner
