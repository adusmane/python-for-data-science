"""
BMI calculator module
Provides functions to calculate BMI and apply limits
"""

import numpy as np
from typing import List, Union


def give_bmi(height: List[Union[int, float]], weight: List[Union[int, float]]) -> List[Union[int, float]]:
    """
    Calculate BMI values from height and weight lists.
    
    Args:
        height: List of heights in meters
        weight: List of weights in kilograms
    
    Returns:
        List of BMI values
    
    Raises:
        ValueError: If lists are different sizes or contain invalid types
    """
    # Check if lists have the same length
    if len(height) != len(weight):
        raise ValueError("Height and weight lists must have the same length")
    
    # Check if lists are not empty
    if not height or not weight:
        raise ValueError("Lists cannot be empty")
    
    # Check if all elements are int or float
    for h, w in zip(height, weight):
        if not isinstance(h, (int, float)) or not isinstance(w, (int, float)):
            raise ValueError("All elements must be integers or floats")
        if h <= 0 or w <= 0:
            raise ValueError("Height and weight must be positive values")
    
    # Convert to numpy arrays for efficient computation
    height_arr = np.array(height)
    weight_arr = np.array(weight)
    
    # Calculate BMI: weight / (height^2)
    bmi_values = weight_arr / (height_arr ** 2)
    
    return bmi_values.tolist()


def apply_limit(bmi: List[Union[int, float]], limit: int) -> List[bool]:
    """
    Apply a limit to BMI values and return boolean list.
    
    Args:
        bmi: List of BMI values
        limit: Limit value to compare against
    
    Returns:
        List of booleans (True if BMI > limit)
    
    Raises:
        ValueError: If bmi list is empty or contains invalid types
    """
    if not bmi:
        raise ValueError("BMI list cannot be empty")
    
    for b in bmi:
        if not isinstance(b, (int, float)):
            raise ValueError("All BMI values must be integers or floats")
    
    return [b > limit for b in bmi]


def main():
    """Test the BMI functions."""
    try:
        height = [2.71, 1.15]
        weight = [165.3, 38.4]
        
        bmi = give_bmi(height, weight)
        print(bmi, type(bmi))
        print(apply_limit(bmi, 26))
        
        # Test error cases
        print("\nTesting error cases:")
        try:
            give_bmi([2.71, 1.15], [165.3])
        except ValueError as e:
            print(f"Error caught: {e}")
        
        try:
            give_bmi([2.71, "invalid"], [165.3, 38.4])
        except ValueError as e:
            print(f"Error caught: {e}")
            
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
