from sys import argv


def get_morse_dict() -> dict:
    """Return the dictionary mapping supported characters to Morse code."""
    NESTED_MORSE = {
        " ": "/ ",
        "A": ".- ", "B": "-... ", "C": "-.-. ", "D": "-.. ",
        "E": ". ", "F": "..-. ", "G": "--. ", "H": ".... ",
        "I": ".. ", "J": ".--- ", "K": "-.- ", "L": ".-.. ",
        "M": "-- ", "N": "-. ", "O": "--- ", "P": ".--. ",
        "Q": "--.- ", "R": ".-. ", "S": "... ", "T": "- ",
        "U": "..- ", "V": "...- ", "W": ".-- ", "X": "-..- ",
        "Y": "-.-- ", "Z": "--.. ",
        "0": "----- ", "1": ".---- ", "2": "..--- ", "3": "...-- ",
        "4": "....- ", "5": "..... ", "6": "-.... ", "7": "--... ",
        "8": "---.. ", "9": "----. ",
    }
    return NESTED_MORSE


def encode(text: str) -> str:
    """Encode text to Morse code.

    Raises AssertionError if text contains an unsupported character.
    """
    morse = get_morse_dict()
    text = text.upper()
    if not all(c in morse for c in text):
        raise AssertionError("the arguments are bad")
    return "".join(morse[c] for c in text).rstrip()


def main():
    """Encode the single command-line argument to Morse code."""
    try:
        if len(argv) != 2:
            raise AssertionError("the arguments are bad")
        print(encode(argv[1]))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
