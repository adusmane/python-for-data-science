"""
This module demonstrates closure functions for repeated computations.
"""

from typing import Union, Callable


def square(x: Union[int, float]) -> Union[int, float]:
    """
    Returns the square of a number.
    
    Args:
        x: A numeric value
    
    Returns:
        x multiplied by itself
    """
    return x * x


def pow(x: Union[int, float]) -> Union[int, float]:
    """
    Raises a number to its own power.
    
    Args:
        x: A numeric value
    
    Returns:
        x raised to the power of x
    """
    return x ** x


def outer(x: Union[int, float], function: Callable) -> Callable:
    """
    Creates a closure that repeatedly applies a function to a value.
    
    Each call to the returned function applies the stored function
    to the current value and updates it.
    
    Args:
        x: Initial value to start with
        function: A function that takes a number and returns a number
    
    Returns:
        A closure function that applies the function on each call
    """
    current = x
    
    def inner() -> float:
        """
        Applies the stored function to the current value.
        
        Returns:
            The result as a float
        """
        nonlocal current
        current = function(current)
        return float(current)
    
    return inner


def main() -> None:
    """Demonstrate the outer closure with square and pow functions."""
    counter1 = outer(3, square)
    print(counter1())
    print(counter1())
    print(counter1())
    print("---")
    
    counter2 = outer(1.5, pow)
    print(counter2())
    print(counter2())
    print(counter2())


if __name__ == "__main__":
    main()
