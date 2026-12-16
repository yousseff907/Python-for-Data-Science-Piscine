import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D list, slice its rows from start to end,
    print the new shape and return the sliced list.

    Prints an error and returns an empty list if the input is invalid.
    """
    try:
        if type(family) is not list:
            raise AssertionError("family must be a list")
        if type(start) is not int or type(end) is not int:
            raise AssertionError("start and end must be int")
        try:
            arr = np.array(family)
        except ValueError:
            raise AssertionError("all rows must have the same size")
        if arr.ndim != 2 or arr.shape[1] == 0:
            raise AssertionError("family must be a non-empty 2D list")
        size = len(family)
        if abs(start) > size or abs(end) > size:
            raise AssertionError("start and end must be within the list")
        real_start = start + size if start < 0 else start
        real_end = end + size if end < 0 else end
        if real_start >= real_end:
            raise AssertionError("start must come before end")
        print(f"My shape is : {arr.shape}")
        print(f"My new shape is : {arr[start:end].shape}")
        return family[start:end]
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return []
