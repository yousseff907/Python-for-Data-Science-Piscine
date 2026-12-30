from S1E9 import Character
from S1E7 import Baratheon, Lannister
from DiamondTrap import King


def subject_tests():
    """Run the tests given in the subject."""
    Joffrey = King("Joffrey")
    print(Joffrey.__dict__)
    Joffrey.set_eyes("blue")
    Joffrey.set_hairs("light")
    print(Joffrey.get_eyes())
    print(Joffrey.get_hairs())
    print(Joffrey.__dict__)


def extra_tests():
    """Run a few more tests on top of the subject's."""
    print("=== MRO ===")
    print([cls.__name__ for cls in King.__mro__])

    print("=== properties ===")
    Tommen = King("Tommen")
    Tommen.eyes = "green"
    Tommen.hairs = "blond"
    print(Tommen.get_eyes(), Tommen.get_hairs())
    print(Tommen.eyes, Tommen.hairs)
    print(Tommen.__dict__)

    print("=== each King has his own values ===")
    print(King("Joffrey").eyes, Tommen.eyes)

    print("=== inherited methods ===")
    print(Tommen)
    Tommen.die()
    print(Tommen.is_alive)
    print(all(isinstance(Tommen, cls)
              for cls in (Baratheon, Lannister, Character)))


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
