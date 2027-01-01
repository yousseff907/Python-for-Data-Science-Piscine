from new_student import Student


def main():
    """Run the two tests given in the subject, then test login."""
    student = Student(name="Edward", surname="agle")
    print(student)
    try:
        student = Student(name="Edward", surname="agle", id="toto")
        print(student)
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
    try:
        student = Student(name="Edward", surname="agle", login="toto")
        print(student)
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
