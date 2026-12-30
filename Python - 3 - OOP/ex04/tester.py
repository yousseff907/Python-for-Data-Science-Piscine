from ft_calculator import calculator


def subject_tests():
    """Run the tests given in the subject."""
    a = [5, 10, 2]
    b = [2, 4, 3]
    calculator.dotproduct(a, b)
    calculator.add_vec(a, b)
    calculator.sous_vec(a, b)


def extra_tests():
    """Run a few more tests on top of the subject's."""
    print("=== floats and negatives ===")
    a = [1.5, -2.0]
    b = [2.0, 0.5]
    calculator.dotproduct(a, b)
    calculator.add_vec(a, b)
    calculator.sous_vec(a, b)
    print("=== vectors are not modified ===")
    print(a, b)
    print("=== also works on an instance ===")
    calculator().dotproduct([1, 0], [0, 1])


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
