"""
Image zoom module
Loads an image, displays information, and shows a zoomed portion
"""

import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def zoom_image(img_array: np.ndarray, x_start: int, x_end: int, y_start: int, y_end: int) -> np.ndarray:
    """
    Zoom into a specific region of the image.
    
    Args:
        img_array: Input image as numpy array
        x_start: Start x coordinate
        x_end: End x coordinate
        y_start: Start y coordinate
        y_end: End y coordinate
    
    Returns:
        Zoomed image as numpy array
    """
    # Slicing the image to zoom in
    zoomed = img_array[y_start:y_end, x_start:x_end]
    return zoomed


def main():
    """Load image, zoom, and display."""
    try:
        # Load the image
        img_array = ft_load("animal.jpeg")
        
        # Print pixel content of the first few rows
        print("Pixel content (first few rows):")
        print(img_array[:3, :3])
        
        # Zoom parameters - adjust these to get a square area
        # For a 400x400 square from the center
        height, width, channels = img_array.shape
        
        # Calculate center and crop to 400x400
        center_x = width // 2
        center_y = height // 2
        crop_size = 400
        
        x_start = center_x - crop_size // 2
        x_end = center_x + crop_size // 2
        y_start = center_y - crop_size // 2
        y_end = center_y + crop_size // 2
        
        # Zoom the image
        zoomed = zoom_image(img_array, x_start, x_end, y_start, y_end)
        
        # If the zoomed image still has 3 channels, convert to grayscale
        if zoomed.shape[2] == 3:
            # Convert to grayscale (simplified - just take first channel)
            zoomed = zoomed[:, :, 0:1]
        
        # Print new shape
        print(f"New shape after slicing: {zoomed.shape}")
        print("Zoomed pixel content (first few rows):")
        print(zoomed[:3, :3])
        
        # Display the image
        fig, axes = plt.subplots(1, 2, figsize=(12, 6))
        
        # Original image
        axes[0].imshow(img_array)
        # Draw rectangle showing zoom area
        rect = plt.Rectangle((x_start, y_start), crop_size, crop_size, 
                           fill=False, edgecolor='red', linewidth=2)
        axes[0].add_patch(rect)
        axes[0].set_title('Original Image with Zoom Area')
        axes[0].axis('off')
        
        # Zoomed image
        if zoomed.shape[2] == 1:
            axes[1].imshow(zoomed.squeeze(), cmap='gray')
        else:
            axes[1].imshow(zoomed)
        axes[1].set_title('Zoomed Image')
        axes[1].axis('off')
        
        plt.tight_layout()
        plt.show()
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please make sure 'animal.jpeg' exists in the current directory.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
