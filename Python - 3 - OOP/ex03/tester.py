from ft_calculator import calculator


def subject_tests():
    """Run the tests given in the subject."""
    v1 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v1 + 5
    print("---")
    v2 = calculator([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    v2 * 5
    print("---")
    v3 = calculator([10.0, 15.0, 20.0])
    v3 - 5
    v3 / 5


def extra_tests():
    """Run a few more tests on top of the subject's."""
    print("=== division by 0 ===")
    v4 = calculator([1.0, 2.0, 3.0])
    v4 / 0
    print("=== vector unchanged after the error ===")
    v4 + 0
    print("=== negative and float scalars ===")
    v4 * -2
    v4 / 0.5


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
