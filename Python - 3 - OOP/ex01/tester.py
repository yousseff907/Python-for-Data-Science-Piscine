from S1E9 import Character
from S1E7 import Baratheon, Lannister


def subject_tests():
    """Run the tests given in the subject."""
    Robert = Baratheon("Robert")
    print(Robert.__dict__)
    print(Robert.__str__)
    print(Robert.__repr__)
    print(Robert.is_alive)
    Robert.die()
    print(Robert.is_alive)
    print(Robert.__doc__)
    print("---")
    Cersei = Lannister("Cersei")
    print(Cersei.__dict__)
    print(Cersei.__str__)
    print(Cersei.is_alive)
    print("---")
    Jaine = Lannister.create_lannister("Jaine", True)
    print(f"Name : {Jaine.first_name, type(Jaine).__name__}, "
          f"Alive : {Jaine.is_alive}")


def extra_tests():
    """Run a few more tests on top of the subject's."""
    print("=== str and repr return strings ===")
    Stannis = Baratheon("Stannis")
    print(Stannis)
    print([Stannis])
    print(type(str(Stannis)).__name__, type(repr(Stannis)).__name__)

    print("=== start dead, custom eyes ===")
    print(Baratheon("Renly", False).__dict__)
    print(Lannister("Tyrion", eyes="green").__dict__)

    print("=== create characters in a chain ===")
    names = ["Tywin", "Kevan", "Lancel"]
    family = [Lannister.create_lannister(name) for name in names]
    family[0].die()
    for member in family:
        print(member.first_name, member.family_name, member.is_alive)

    print("=== Character is still abstract ===")
    print(isinstance(Stannis, Character))
    try:
        Character("hodor")
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


def main():
    """Run the subject's tests, then the extra ones."""
    subject_tests()
    print()
    extra_tests()


if __name__ == "__main__":
    main()
