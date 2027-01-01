from statistics import ft_statistics


def subject_tests():
    """Run the tests given in the subject."""
    ft_statistics(1, 42, 360, 11, 64,
                  toto="mean", tutu="median", tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575,
                  hello="std", world="var")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575,
                  ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")


def extra_tests():
    """Run a few more tests on top of the subject's."""
    print("=== even count ===")
    ft_statistics(4, 1, 3, 2, a="median", b="quartile")
    print("=== one number ===")
    ft_statistics(7, a="mean", b="median", c="quartile", d="std", e="var")
    print("=== bad args: 2 ERROR ===")
    ft_statistics(1, "a", None, a="mean", b="median", c="heheh")
    print("=== bool is not a number: 1 ERROR ===")
    ft_statistics(1, True, a="mean")
    print("=== number too big: 1 ERROR ===")
    ft_statistics(10 ** 400, a="mean")
    print("=== kwargs value is not a string: nothing ===")
    ft_statistics(1, 2, a=["mean"], b=42)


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
