"""
Image rotate module
Loads an image, cuts a square, and transposes it
"""

import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def transpose_image(image: np.ndarray) -> np.ndarray:
    """
    Transpose a 2D image manually (no libraries allowed for transpose).
    
    Args:
        image: 2D or 3D image array
    
    Returns:
        Transposed image array
    
    Raises:
        ValueError: If image is not 2D or 3D
    """
    if image.ndim == 2:
        # For 2D array
        height, width = image.shape
        transposed = np.zeros((width, height), dtype=image.dtype)
        for i in range(height):
            for j in range(width):
                transposed[j, i] = image[i, j]
        return transposed
    
    elif image.ndim == 3:
        # For 3D array (preserve channel dimension)
        height, width, channels = image.shape
        transposed = np.zeros((width, height, channels), dtype=image.dtype)
        for i in range(height):
            for j in range(width):
                transposed[j, i, :] = image[i, j, :]
        return transposed
    
    else:
        raise ValueError(f"Unsupported image dimensions: {image.ndim}. Expected 2 or 3.")


def main():
    """Load image, crop square, transpose, and display."""
    try:
        # Load the image
        img_array = ft_load("animal.jpeg")
        
        # Convert to grayscale if it's RGB
        if img_array.ndim == 3 and img_array.shape[2] == 3:
            # Simple grayscale conversion using luminance
            gray = np.dot(img_array[..., :3], [0.299, 0.587, 0.114])
            # Keep as 2D array
            img_gray = gray.astype(np.uint8)
        else:
            img_gray = img_array
        
        # Crop a square from the center (400x400)
        height, width = img_gray.shape[:2]
        crop_size = 400
        
        center_x = width // 2
        center_y = height // 2
        
        x_start = center_x - crop_size // 2
        x_end = center_x + crop_size // 2
        y_start = center_y - crop_size // 2
        y_end = center_y + crop_size // 2
        
        # Crop the square
        square = img_gray[y_start:y_end, x_start:x_end]
        
        # Print information about the square
        print(f"Square shape: {square.shape}")
        print("Square pixel content (first few rows):")
        print(square[:3, :3])
        
        # Transpose the square
        transposed = transpose_image(square)
        
        # Print new shape after transpose
        print(f"New shape after Transpose: {transposed.shape}")
        print("Transposed pixel content (first few rows):")
        print(transposed[:3, :3])
        
        # Display the images
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        # Original image with crop area
        axes[0].imshow(img_gray, cmap='gray')
        rect = plt.Rectangle((x_start, y_start), crop_size, crop_size, 
                           fill=False, edgecolor='red', linewidth=2)
        axes[0].add_patch(rect)
        axes[0].set_title('Original Image')
        axes[0].axis('off')
        
        # Cropped square
        axes[1].imshow(square, cmap='gray')
        axes[1].set_title(f'Cropped Square\n({crop_size}x{crop_size})')
        axes[1].axis('off')
        
        # Transposed image
        axes[2].imshow(transposed, cmap='gray')
        axes[2].set_title(f'Transposed\n({transposed.shape[0]}x{transposed.shape[1]})')
        axes[2].axis('off')
        
        plt.tight_layout()
        plt.show()
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please make sure 'animal.jpeg' exists in the current directory.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
