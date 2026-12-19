"""
This module provides a function to compute various statistical measures
from a variable number of arguments.
"""

from typing import Any
import math


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """
    Computes and displays requested statistics from a list of numbers.
    
    The function accepts any number of numeric arguments and computes
    statistics based on keyword arguments that specify which measures
    to display: mean, median, quartile, std, or var.
    
    Args:
        *args: Variable number of numeric values
        **kwargs: Keywords specifying which statistics to print
    """
    # Extract valid numbers from arguments
    data = []
    for value in args:
        if isinstance(value, (int, float)):
            data.append(value)
    
    # Handle case with no valid data
    if len(data) == 0:
        for key in kwargs:
            if kwargs[key] in ["mean", "median", "quartile", "std", "var"]:
                print("ERROR")
        return
    
    # Sort data for calculations
    sorted_data = sorted(data)
    n = len(sorted_data)
    
    # Helper to calculate median
    def get_median(lst):
        if len(lst) == 0:
            return None
        if len(lst) % 2 == 1:
            return float(lst[len(lst) // 2])
        else:
            return float((lst[len(lst) // 2 - 1] + lst[len(lst) // 2]) / 2)
    
    # Calculate mean
    total = sum(data)
    mean_value = total / n
    
    # Calculate median
    median_value = get_median(sorted_data)
    
    # Calculate quartiles (25% and 75%)
    # Method: Include the median in both halves for odd n
    # This matches the expected output for the given test case
    if n % 2 == 0:
        lower_half = sorted_data[:n // 2]
        upper_half = sorted_data[n // 2:]
    else:
        # Include median in both halves
        lower_half = sorted_data[:n // 2 + 1]
        upper_half = sorted_data[n // 2:]
    
    q1_value = get_median(lower_half)
    q3_value = get_median(upper_half)
    
    # Calculate variance and standard deviation
    variance_value = sum((x - mean_value) ** 2 for x in data) / n
    std_value = math.sqrt(variance_value)
    
    # Store all computed values
    results = {
        "mean": mean_value,
        "median": median_value,
        "quartile": [q1_value, q3_value],
        "var": variance_value,
        "std": std_value
    }
    
    # Display requested statistics
    for key in kwargs:
        requested = kwargs[key]
        if requested in results:
            if requested == "quartile":
                print(f"quartile : {results[requested]}")
            else:
                print(f"{requested} : {results[requested]}")
        elif requested in ["mean", "median", "std", "var"]:
            print("ERROR")


def main() -> None:
    """Test the statistics function with sample inputs."""
    ft_statistics(1, 42, 360, 11, 64, toto="mean", tutu="median", tata="quartile")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, hello="std", world="var")
    print("-----")
    ft_statistics(5, 75, 450, 18, 597, 27474, 48575, ejfhhe="heheh", ejdjdejn="kdekem")
    print("-----")
    ft_statistics(toto="mean", tutu="median", tata="quartile")


if __name__ == "__main__":
    main()
