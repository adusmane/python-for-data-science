"""
Image filtering module
Applies various color filters to images
"""

import numpy as np
import sys

# Try to set up matplotlib GUI backend
backends_tried = []
backend_working = None

for backend in ['TkAgg', 'Qt5Agg', 'GTK3Agg', 'MacOSX', 'WebAgg', 'Agg']:
    try:
        import matplotlib
        matplotlib.use(backend, force=True)
        import matplotlib.pyplot as plt
        # Test if it works
        plt.figure()
        plt.close()
        backend_working = backend
        print(f"✅ Using matplotlib backend: {backend}")
        break
    except Exception as e:
        backends_tried.append(backend)
        continue

if backend_working is None:
    print(f"⚠️ Warning: No GUI backend found. Tried: {', '.join(backends_tried)}")
    print("   Images will be saved to files instead.")
    # Fall back to Agg (non-interactive)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt


def ft_invert(array: np.ndarray) -> np.ndarray:
    """
    Inverts the color of the image received.
    Allowed operators: =, +, -, *
    """
    result = np.copy(array)
    result = 255 - result
    return result


def ft_red(array: np.ndarray) -> np.ndarray:
    """
    Applies a red filter to the image.
    Allowed operators: =, *
    """
    result = np.copy(array)
    result[:, :, 1] = 0
    result[:, :, 2] = 0
    return result


def ft_green(array: np.ndarray) -> np.ndarray:
    """
    Applies a green filter to the image.
    Allowed operators: =, -
    """
    result = np.copy(array)
    result[:, :, 0] = 0
    result[:, :, 2] = 0
    return result


def ft_blue(array: np.ndarray) -> np.ndarray:
    """
    Applies a blue filter to the image.
    Allowed operators: =
    """
    result = np.copy(array)
    result[:, :, 0] = 0
    result[:, :, 1] = 0
    return result


def ft_grey(array: np.ndarray) -> np.ndarray:
    """
    Converts the image to grayscale.
    Allowed operators: =, /
    """
    result = np.copy(array)
    gray = np.dot(result[..., :3], [0.299, 0.587, 0.114])
    gray = gray.astype(np.uint8)
    result = np.stack([gray, gray, gray], axis=2)
    return result


def display_filters(array: np.ndarray, output_dir: str = "filtered_output"):
    """
    Display all filtered images in a grid or save them if display is unavailable.
    """
    import os
    from PIL import Image
    
    filters = {
        'Original': None,
        'Invert': ft_invert,
        'Red': ft_red,
        'Green': ft_green,
        'Blue': ft_blue,
        'Grey': ft_grey
    }
    
    # Check if we have a working GUI backend
    if 'Agg' in matplotlib.get_backend() or backend_working is None:
        # No GUI available, save images
        print("\n📁 No GUI available. Saving images to files...")
        os.makedirs(output_dir, exist_ok=True)
        
        # Save original
        Image.fromarray(array).save(f"{output_dir}/original.jpg")
        
        # Apply and save each filter
        for name, func in filters.items():
            if name == 'Original':
                img = array
            else:
                img = func(array)
            
            filename = f"{output_dir}/{name.lower()}.jpg"
            Image.fromarray(img).save(filename)
            print(f"  ✅ Saved: {filename}")
        
        print(f"\n✅ All images saved to '{output_dir}/' directory")
        print("   Open them with any image viewer.")
        return
    
    # GUI available, display images
    try:
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        axes = axes.flatten()
        
        for idx, (name, func) in enumerate(filters.items()):
            if func is None:
                img = array
            else:
                img = func(array)
            
            axes[idx].imshow(img)
            axes[idx].set_title(name, fontsize=14)
            axes[idx].axis('off')
        
        plt.tight_layout()
        plt.show(block=True)
        print("✅ Images displayed successfully!")
        
    except Exception as e:
        print(f"❌ Error displaying images: {e}")
        print("   Falling back to saving images...")
        # Fallback: save images
        os.makedirs(output_dir, exist_ok=True)
        for name, func in filters.items():
            if name == 'Original':
                img = array
            else:
                img = func(array)
            filename = f"{output_dir}/{name.lower()}.jpg"
            Image.fromarray(img).save(filename)
            print(f"  ✅ Saved: {filename}")


def main():
    """Test the filter functions."""
    try:
        from load_image import ft_load
        
        array = ft_load("landscape.jpg")
        
        print("\n" + "="*60)
        print("Applying filters and displaying/saving images...")
        print("="*60)
        
        # Display or save all filters
        display_filters(array)
        
        # Print docstrings
        print("\n" + "="*60)
        print("Function Documentation:")
        print("="*60)
        print(f"Invert: {ft_invert.__doc__}")
        print(f"Red: {ft_red.__doc__}")
        print(f"Green: {ft_green.__doc__}")
        print(f"Blue: {ft_blue.__doc__}")
        print(f"Grey: {ft_grey.__doc__}")
        print("="*60)
        print("✅ Exercise 05 completed successfully!")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please make sure 'landscape.jpg' exists in the current directory.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
