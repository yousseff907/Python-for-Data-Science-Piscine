from in_out import outer
from in_out import square
from in_out import pow


def subject_tests():
    """Run the tests given in the subject."""
    my_counter = outer(3, square)
    print(my_counter())
    print(my_counter())
    print(my_counter())
    print("---")
    another_counter = outer(1.5, pow)
    print(another_counter())
    print(another_counter())
    print(another_counter())


def extra_tests():
    """Run a few more tests on top of the subject's."""
    print("=== each counter has its own value ===")
    first = outer(2, square)
    second = outer(10, square)
    print(first(), second(), first(), second())

    print("=== zero and negative ===")
    print(outer(0, pow)(), outer(-3, square)(), outer(-2, pow)())

    print("=== result too big: OverflowError on the 5th call ===")
    big = outer(1.5, pow)
    for _ in range(5):
        print(big())

    print("=== not a number, not a function: error then None ===")
    print(outer("hello", square)())
    print(outer(3, None)())


def main():
    """Run the subject's tests, then the extra ones."""
    try:
        subject_tests()
        print()
        extra_tests()
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
