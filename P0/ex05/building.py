import string
import sys


def main() -> None:
    """Count characters in a text and display statistics."""
    if len(sys.argv) > 2:
        print("AssertionError: more than one argument is provided")
        return
    if len(sys.argv) == 2:
        text = sys.argv[1]
    else:
        print("What is the text to count?")
        text = sys.stdin.readline()
    print(f"The text contains {len(text)} characters:")
    print(f"{sum(c.isupper() for c in text)} upper letters")
    print(f"{sum(c.islower() for c in text)} lower letters")
    print(f"{sum(c in string.punctuation for c in text)} punctuation marks")
    print(f"{sum(c.isspace() for c in text)} spaces")
    print(f"{sum(c.isdigit() for c in text)} digits")


if __name__ == "__main__":
    main()
