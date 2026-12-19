Array


## Prerequisites

- Python 3.10 or higher
- Required libraries:
  - NumPy
  - Pillow (PIL)
  - Matplotlib

## Installation

```bash
# Install required packages
pip install numpy pillow matplotlib

# Optional: Install flake8 for code style checking
pip install flake8
```

## Project Structure

```
.
├── ex00/                    # BMI Calculator
│   ├── give_bmi.py         # BMI calculation functions
│   └── tester.py           # Test script
├── ex01/                    # 2D Array Slicing
│   ├── array2D.py          # Array manipulation functions
│   └── test_array2D.py     # Test script
├── ex02/                    # Image Loading
│   ├── load_image.py       # Image loading functions
│   ├── tester.py           # Test script
│   └── landscape.jpg       # Required image file
├── ex03/                    # Image Zoom
│   ├── load_image.py       # Image loading functions
│   ├── zoom.py             # Zoom functionality
│   └── animal.jpeg         # Required image file
├── ex04/                    # Image Rotation
│   ├── load_image.py       # Image loading functions
│   ├── rotate.py           # Rotation functionality
│   └── animal.jpeg         # Required image file
└── ex05/                    # Image Filters
    ├── load_image.py       # Image loading functions
    ├── pimp_image.py       # Color filter functions
    ├── tester.py           # Test script
    └── landscape.jpg       # Required image file
```

## Setup Instructions

### 1. Prepare Image Files

Place the required images in the appropriate directories:

```bash
# For Exercises 02 and 05
cp /path/to/your/image.jpg ex02/landscape.jpg
cp /path/to/your/image.jpg ex05/landscape.jpg

# For Exercises 03 and 04
cp /path/to/your/animal.jpg ex03/animal.jpeg
cp /path/to/your/animal.jpg ex04/animal.jpeg
```

If you don't have images, create a test image:

```python
from PIL import Image
import numpy as np

# Create a test image
img_array = np.random.randint(0, 255, (257, 450, 3), dtype=np.uint8)
img = Image.fromarray(img_array)
img.save("landscape.jpg")
```

## Exercise Descriptions

### Exercise 00: Give my BMI
**Directory:** `ex00/`

Calculates BMI (Body Mass Index) from height and weight lists.

**Functions:**
- `give_bmi(height, weight)`: Calculates BMI values
- `apply_limit(bmi, limit)`: Applies a limit to BMI values

**Run:**
```bash
cd ex00
python tester.py
```

**Expected Output:**
```
[22.507863455018317, 29.0359168241966] <class 'list'>
[False, True]
```

---

### Exercise 01: 2D Array
**Directory:** `ex01/`

Slices 2D arrays and prints shape information.

**Function:**
- `slice_me(family, start, end)`: Slices a 2D array

**Run:**
```bash
cd ex01
python test_array2D.py
```

**Expected Output:**
```
My shape is : (4, 2)
My new shape is : (2, 2)
[[1.8, 78.4], [2.15, 102.7]]
My shape is : (4, 2)
My new shape is : (1, 2)
[[2.15, 102.7]]
```

---

### Exercise 02: Load My Image
**Directory:** `ex02/`

Loads images and displays their format and pixel content.

**Function:**
- `ft_load(path)`: Loads an image and returns it as a NumPy array

**Run:**
```bash
cd ex02
python tester.py
```

**Expected Output:**
```
The shape of image is: (257, 450, 3)
[[[19 42 83]
  [23 42 84]
  [28 43 84]
  ...
  [ 0  0  0]
  [ 1  1  1]
  [ 1  1  1]]]
```

---

### Exercise 03: Zoom on Me
**Directory:** `ex03/`

Loads an image, zooms into a specific region, and displays the result.

**Run:**
```bash
cd ex03
python zoom.py
```

**Features:**
- Displays image shape and pixel content
- Crops a square region from the center
- Converts to grayscale
- Shows both original and zoomed images

---

### Exercise 04: Rotate Me
**Directory:** `ex04/`

Crops a square from an image and transposes it (manual implementation).

**Run:**
```bash
cd ex04
python rotate.py
```

**Features:**
- Crops a 400x400 square from the center
- Manual transpose implementation (no libraries used)
- Displays original, cropped, and transposed images

---

### Exercise 05: Pimp My Image
**Directory:** `ex05/`

Applies various color filters to images.

**Functions:**
- `ft_invert(array)`: Inverts colors
- `ft_red(array)`: Applies red filter
- `ft_green(array)`: Applies green filter
- `ft_blue(array)`: Applies blue filter
- `ft_grey(array)`: Converts to grayscale

**Run:**
```bash
cd ex05
python tester.py
```

**Color Filters:**
- Invert: 255 - pixel_value
- Red: Keep only red channel
- Green: Keep only green channel
- Blue: Keep only blue channel
- Grey: Convert to grayscale using luminance formula

---

## Error Handling

All exercises include comprehensive error handling for:
- Invalid file paths
- Unsupported image formats
- Incorrect data types
- Empty or mismatched lists
- Missing image files

## Code Style

The code follows PEP 8 standards and includes:
- Proper docstrings for all functions
- Type hints
- Explicit imports
- No global variables
- Main guard pattern

## Testing

Each exercise includes a test script (`tester.py` or similar) that demonstrates the functionality and handles error cases.

## Contributing

1. Follow the coding standards (flake8)
2. Add docstrings to all functions
3. Include error handling
4. Test your code thoroughly

## Troubleshooting

### Common Issues:

**FileNotFoundError:**
```
Error: Image file 'landscape.jpg' not found
```
**Solution:** Place the image file in the correct directory.

**ModuleNotFoundError:**
```
ModuleNotFoundError: No module named 'PIL'
```
**Solution:** Install required packages:
```bash
pip install pillow numpy matplotlib
```

**Image Format Error:**
```
Unsupported image format: PNG. Only JPG/JPEG are supported.
```
**Solution:** Use JPG/JPEG images or convert them.

## License

42 School

## Author

Cdusmane

## Quick Commands

```bash
# Run all tests
cd ex00 && python tester.py
cd ../ex01 && python test_array2D.py
cd ../ex02 && python tester.py
cd ../ex03 && python zoom.py
cd ../ex04 && python rotate.py
cd ../ex05 && python tester.py

# Check code style
flake8 ex*/**.py

# Clean up
find . -type d -name "__pycache__" -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
```
