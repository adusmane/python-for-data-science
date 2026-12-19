"""
2D array slicing module
Provides functions to slice 2D arrays
"""

from typing import List, Any


def slice_me(family: List[List[Any]], start: int, end: int) -> List[List[Any]]:
    """
    Slice a 2D array and print shape information.
    
    Args:
        family: 2D list (list of lists)
        start: Start index for slicing
        end: End index for slicing
    
    Returns:
        Sliced version of the 2D array
    
    Raises:
        TypeError: If family is not a list of lists
        ValueError: If rows have different lengths or array is empty
    """
    # Check if family is a list
    if not isinstance(family, list):
        raise TypeError("Input must be a list")
    
    # Check if family is not empty
    if not family:
        raise ValueError("Input list cannot be empty")
    
    # Check if all rows are lists and have the same length
    row_length = None
    for i, row in enumerate(family):
        if not isinstance(row, list):
            raise TypeError(f"Row {i} must be a list")
        if row_length is None:
            row_length = len(row)
        elif len(row) != row_length:
            raise ValueError(f"All rows must have the same length. Row {i} has length {len(row)}, expected {row_length}")
    
    # Print original shape
    print(f"My shape is : ({len(family)}, {len(family[0])})")
    
    # Perform slicing
    sliced = family[start:end]
    
    # Print new shape
    if sliced:
        print(f"My new shape is : ({len(sliced)}, {len(sliced[0])})")
    else:
        print(f"My new shape is : (0, {len(family[0])})")
    
    return sliced


def main():
    """Test the slice_me function."""
    try:
        family = [
            [1.80, 78.4],
            [2.15, 102.7],
            [2.10, 98.5],
            [1.88, 75.2]
        ]
        
        print(slice_me(family, 0, 2))
        print(slice_me(family, 1, -2))
        
        # Test error cases
        print("\nTesting error cases:")
        try:
            slice_me([], 0, 2)
        except ValueError as e:
            print(f"Error caught: {e}")
            
        try:
            slice_me([[1, 2], [3]], 0, 2)
        except ValueError as e:
            print(f"Error caught: {e}")
            
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
