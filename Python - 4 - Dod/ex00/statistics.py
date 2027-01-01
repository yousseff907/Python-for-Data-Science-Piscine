from typing import Any


def are_valid(args: tuple) -> bool:
    """Return True if args is not empty and holds only ints or floats."""
    return len(args) > 0 and all(type(x) in (int, float) for x in args)


def mean(args: tuple) -> float:
    """Return the sum of the numbers divided by how many there are."""
    return sum(args) / len(args)


def median(args: tuple) -> int | float:
    """Return the middle number once sorted.

    With an even count, return the mean of the two middle numbers.
    """
    numbers = sorted(args)
    middle = len(numbers) // 2
    if len(numbers) % 2 == 1:
        return numbers[middle]
    return (numbers[middle - 1] + numbers[middle]) / 2


def percentile(args: tuple, fraction: float) -> float:
    """Return the value found at the given fraction of the sorted numbers.

    If the position falls between two numbers, interpolate them.
    """
    numbers = sorted(args)
    position = (len(numbers) - 1) * fraction
    low = int(position)
    high = min(low + 1, len(numbers) - 1)
    gap = numbers[high] - numbers[low]
    return float(numbers[low] + gap * (position - low))


def quartile(args: tuple) -> list[float]:
    """Return the 25% and 75% quartiles."""
    return [percentile(args, 0.25), percentile(args, 0.75)]


def var(args: tuple) -> float:
    """Return the mean of the squared distances to the mean."""
    average = mean(args)
    return sum((x - average) ** 2 for x in args) / len(args)


def std(args: tuple) -> float:
    """Return the square root of the variance."""
    return var(args) ** 0.5


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Print the statistics of args asked for by the values of kwargs.

    Known values: mean, median, quartile, std, var. Others are ignored.
    Prints ERROR for each known one if args is empty or not all numbers.
    """
    functions = {"mean": mean, "median": median, "quartile": quartile,
                 "std": std, "var": var}
    valid = are_valid(args)
    for name in kwargs.values():
        if type(name) is not str or name not in functions:
            continue
        if not valid:
            print("ERROR")
            continue
        try:
            print(f"{name} : {functions[name](args)}")
        except Exception:
            print("ERROR")
