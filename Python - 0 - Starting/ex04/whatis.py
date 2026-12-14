from sys import argv

try:
    if len(argv) > 2:
        raise AssertionError("more than one argument is provided")
    if len(argv) == 2:
        try:
            number = int(argv[1])
        except ValueError:
            raise AssertionError("argument is not an integer")
        if number % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
except AssertionError as e:
    print(f"AssertionError: {e}")
