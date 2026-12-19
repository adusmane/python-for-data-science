import sys


def main() -> None:
    """Check whether the given integer is even or odd."""
    if len(sys.argv) <= 1:
        return

    if len(sys.argv) > 2:
        print("AssertionError: more than one argument is provided")
        return

    try:
        num = int(sys.argv[1])
        if num % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
    except ValueError:
        print("AssertionError: argument is not an integer")


if __name__ == "__main__":
    main()
