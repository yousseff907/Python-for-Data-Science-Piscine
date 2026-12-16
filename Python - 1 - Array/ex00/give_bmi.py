import numpy as np


def check_numbers(values: list, name: str) -> None:
    """Raise AssertionError unless values is a list of positive,
    finite ints or floats."""
    if type(values) is not list:
        raise AssertionError(f"{name} must be a list")
    for x in values:
        if type(x) not in (int, float):
            raise AssertionError(f"{name} must contain only int or float")
        if x <= 0 or not np.isfinite(x):
            raise AssertionError(f"{name} values must be positive and finite")


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Return the list of BMI values (weight / height ** 2).

    Prints an error and returns an empty list if the input is invalid.
    """
    try:
        check_numbers(height, "height")
        check_numbers(weight, "weight")
        if len(height) != len(weight):
            raise AssertionError("height and weight must have the same size")
        return (np.array(weight) / np.array(height) ** 2).tolist()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return a list of booleans: True where the BMI is above limit.

    Prints an error and returns an empty list if the input is invalid.
    """
    try:
        check_numbers(bmi, "bmi")
        if type(limit) is not int:
            raise AssertionError("limit must be an int")
        return (np.array(bmi) > limit).tolist()
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []
