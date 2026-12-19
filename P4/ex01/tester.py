"""
Tester for Exercise 01: Outer/Inner
"""

from in_out import outer, square, pow

def main() -> None:
    """Test the outer closure with square and pow."""
    my_counter = outer(3, square)
    print(my_counter())
    print(my_counter())
    print(my_counter())
    print("---")
    
    another_counter = outer(1.5, pow)
    print(another_counter())
    print(another_counter())
    print(another_counter())

if __name__ == "__main__":
    main()
