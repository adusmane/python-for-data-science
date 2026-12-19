"""
Image loading module
Provides functions to load and display image information
"""

import numpy as np
from PIL import Image
from typing import Any


def ft_load(path: str) -> np.ndarray:
    """
    Load an image and print its format and pixel content in RGB format.
    
    Args:
        path: Path to the image file (JPG or JPEG format)
    
    Returns:
        NumPy array containing the image pixels in RGB format
    
    Raises:
        FileNotFoundError: If the image file doesn't exist
        ValueError: If the image format is not supported
        Exception: For other image loading errors
    """
    try:
        # Open the image
        img = Image.open(path)
        
        # Check if format is JPG or JPEG
        if img.format not in ['JPEG', 'JPG']:
            raise ValueError(f"Unsupported image format: {img.format}. Only JPG/JPEG are supported.")
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Convert to numpy array
        img_array = np.array(img)
        
        # Print shape information
        print(f"The shape of image is: {img_array.shape}")
        
        return img_array
        
    except FileNotFoundError:
        raise FileNotFoundError(f"Error: Image file '{path}' not found")
    except Exception as e:
        raise Exception(f"Error loading image: {str(e)}")


def main():
    """Test the ft_load function."""
    try:
        # This test assumes you have a landscape.jpg file
        # You should create one or use a different image for testing
        try:
            img_array = ft_load("landscape.jpg")
            print(img_array)
        except FileNotFoundError:
            print("Note: 'landscape.jpg' not found for testing. Please provide a valid image.")
            
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
