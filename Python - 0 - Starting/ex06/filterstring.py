from sys import argv
from ft_filter import ft_filter


def parse_arguments(arguments: list) -> tuple:
    """Return (S, N) from the command-line arguments.

    Raises AssertionError if there are not exactly two arguments
    or if N is not an integer.
    """
    if len(arguments) != 3:
        raise AssertionError("the arguments are bad")
    try:
        n = int(arguments[2])
    except ValueError:
        raise AssertionError("the arguments are bad")
    return arguments[1], n


def main():
    """Print the words of S that are longer than N characters."""
    try:
        s, n = parse_arguments(argv)
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return
    words = [word for word in ft_filter(lambda w: len(w) > n, s.split())]
    print(words)


if __name__ == "__main__":
    main()
