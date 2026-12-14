from string import punctuation

def get_count(text: str) -> dict:
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    punct = sum(1 for c in text if c in punctuation)
    spaces = sum(1 for c in text if c.isspace())
    digits = sum(1 for c in text if c.isdigit())
    return{"upper": upper, "lower": lower, "punct": punct,
           "spaces": spaces, "digits": digits}

def input_string() -> str:
    return(input())

def validate_argument(arguments: list):

def main():
    