from string import punctuation
from sys import argv, stdin, exit


def get_count(text: str) -> dict:
    """Count upper, lower, punctuation, space and digit characters.

    Returns a dict with keys: upper, lower, punct, spaces, digits.
    """
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    punct = sum(1 for c in text if c in punctuation)
    spaces = sum(1 for c in text if c.isspace())
    digits = sum(1 for c in text if c.isdigit())
    return {"upper": upper, "lower": lower, "punct": punct,
            "spaces": spaces, "digits": digits}


def input_string() -> str:
    """Prompt the user and read one line from stdin (newline included).

    Exits with status 1 on Ctrl+C or a read error.
    """
    try:
        print("What is the text to count?")
        return stdin.readline()
    except KeyboardInterrupt:
        print()
        exit(1)
    except (UnicodeDecodeError, OSError) as e:
        print(f"{type(e).__name__}: {e}")
        exit(1)


def validate_argument(arguments: list) -> str:
    """Return the text to count from the command-line arguments.

    Raises AssertionError if more than one argument is given.
    Prompts the user if no argument or an empty one is given.
    """
    if len(arguments) > 2:
        raise AssertionError("more than one argument is provided")
    if len(arguments) == 2 and arguments[1]:
        return arguments[1]
    return input_string()


def main():
    """Get the text, count its characters and print the results."""
    try:
        text = validate_argument(argv)
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return
    counts = get_count(text)
    print(f"The text contains {len(text)} characters:")
    print(f"{counts['upper']} upper letters")
    print(f"{counts['lower']} lower letters")
    print(f"{counts['punct']} punctuation marks")
    print(f"{counts['spaces']} spaces")
    print(f"{counts['digits']} digits")


if __name__ == "__main__":
    main()
