from typing import Any


def callLimit(limit: int):
    """Return a decorator that blocks a function after limit calls."""
    count = 0

    def callLimiter(function):
        """Return a version of function that can run limit times."""

        def limit_function(*args: Any, **kwds: Any):
            """Run function and return its result, or print an error.

            Prints an error if the limit is reached or if the call fails.
            """
            nonlocal count
            try:
                if count < limit:
                    count += 1
                    return function(*args, **kwds)
                print(f"Error: {function} call too many times")
            except Exception as e:
                print(f"{type(e).__name__}: {e}")
            return None

        return limit_function

    return callLimiter
