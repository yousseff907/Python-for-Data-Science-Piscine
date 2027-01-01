from callLimit import callLimit


def main():
    """Run the tests given in the subject, then two more."""
    @callLimit(3)
    def f():
        """Print f()."""
        print("f()")

    @callLimit(1)
    def g():
        """Print g()."""
        print("g()")

    @callLimit(2)
    def divide(a, b):
        """Return a / b."""
        return a / b

    for i in range(3):
        f()
        g()
    print("---")
    print(divide(6, 2))
    divide(1, 0)


if __name__ == "__main__":
    main()
