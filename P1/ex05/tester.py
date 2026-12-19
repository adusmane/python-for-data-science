"""
Exercise 05:  Tester
Display all filters in a single grid
"""

import warnings
warnings.filterwarnings("ignore", category=UserWarning)

from load_image import ft_load
from pimp_image import ft_invert, ft_red, ft_green, ft_blue, ft_grey
import matplotlib.pyplot as plt

# Load the image
array = ft_load("landscape.jpg")

print("\n" + "="*50)
print("APPLYING FILTERS - DISPLAYING ALL AT ONCE")
print("="*50)

# Define filters
filters = {
    'Original': None,
    'Invert': ft_invert,
    'Red': ft_red,
    'Green': ft_green,
    'Blue': ft_blue,
    'Grey': ft_grey
}

# Create a 2x3 grid
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
axes = axes.flatten()

# Display each image in the grid
for idx, (name, func) in enumerate(filters.items()):
    if func is None:
        img = array
    else:
        img = func(array)
    
    axes[idx].imshow(img)
    axes[idx].set_title(name, fontsize=14)
    axes[idx].axis('off')

plt.tight_layout()
plt.show(block=True)  # This will show all images in one window

print("\n" + "="*50)
print("✅ All filters applied and displayed together!")
print("="*50)

# Print docstrings
print(f"\nInvert: {ft_invert.__doc__}")
print(f"Red: {ft_red.__doc__}")
print(f"Green: {ft_green.__doc__}")
print(f"Blue: {ft_blue.__doc__}")
print(f"Grey: {ft_grey.__doc__}")
