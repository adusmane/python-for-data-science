import sys

from ft_filter import ft_filter


def main() -> None:
    """Filter words from a string based on minimum length."""
    if len(sys.argv) != 3:
        print("AssertionError: the arguments are bad")
        return

    try:
        string = sys.argv[1]
        length = int(sys.argv[2])
    except ValueError:
        print("AssertionError: the arguments are bad")
        return

    words = string.split()
    result = [word for word in ft_filter(lambda word: len(word) > length, words)]

    print(result)


if __name__ == "__main__":
    main()
