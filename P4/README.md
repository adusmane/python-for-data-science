Piscine Python for Data Science ,Data Oriented Design

Project Overview
This project consists of four exercises focused on structure design, statistical calculations, closures, decorators, and dataclasses in Python.

Table of Contents
- [Exercise 00: Calculate my statistics](#exercise-00-calculate-my-statistics)
- [Exercise 01: Outer_inner](#exercise-01-outer_inner)
- [Exercise 02: my first decorator](#exercise-02-my-first-decorator)
- [Exercise 03: data class](#exercise-03-data-class)
- [Installation](#installation)
- [Usage](#usage)
- [Testing](#testing)

---

Exercise 00: Calculate my statistics

Directory: `ex00/`
Files: `statistics.py`, `tester.py`

Description
This exercise implements a function that calculates various statistical measures from a variable number of arguments. The function accepts any number of numeric values and computes:
- Mean
- Median
- Quartile (25% and 75%)
- Standard Deviation
- Variance

Implementation Details
The `ft_statistics` function takes `*args` for the data values and `**kwargs` to specify which statistics to compute. It handles edge cases such as empty input and invalid data types gracefully.

Key Features
- Handles variable number of numeric arguments
- Validates input data types
- Provides error messages for invalid requests
- Uses a helper function for median calculations

Example Usage
```python
from statistics import ft_statistics

ft_statistics(1, 42, 360, 11, 64, toto="mean", tutu="median", tata="quartile")
# Output:
# mean : 95.6
# median : 42.0
# quartile : [11.0, 64.0]
```

---

Exercise 01: Outer_inner

Directory: `ex01/`
Files: `in_out.py`, `tester.py`

Description
This exercise demonstrates closures and function composition. It implements:
- A `square` function that returns the square of a number
- A `pow` function that raises a number to its own power
- An `outer` function that creates a closure to repeatedly apply a function to a value

Implementation Details
The `outer` function uses a closure with `nonlocal` to maintain state between calls. Each call to the returned inner function applies the stored function to the current value and updates it.

Key Features
- No global variables used
- Uses closures with `nonlocal` keyword
- Demonstrates function composition
- Returns float values

Example Usage
```python
from in_out import outer, square

my_counter = outer(3, square)
print(my_counter())  # 9.0
print(my_counter())  # 81.0
print(my_counter())  # 6561.0
```

---

Exercise 02: my first decorator

Directory:`ex02/`
Files:`callLimit.py`, `tester.py`

Description
This exercise implements a decorator that limits how many times a function can be called. When the call limit is exceeded, the decorator prints an error message.

Implementation Details
The `callLimit` function takes a limit parameter and returns a decorator. The decorator tracks the number of calls and blocks execution once the limit is reached.

Key Features
- Function call limiting
- Error messages with function reference
- Works with any function signature
- Returns None when limit exceeded

Example Usage
```python
from callLimit import callLimit

@callLimit(3)
def f():
    print("f()")

@callLimit(1)
def g():
    print("g()")

f()  # OK
g()  # OK
f()  # OK
g()  # Error: <function g> call too many times
```

---

Exercise 03: data class

Directory: `ex03/`
Files: `new_student.py`, `tester.py`

Description
This exercise implements a Student dataclass with auto-generated attributes. The class automatically generates:
A login from the student's name and surname
A random ID using the `generate_id` function

Implementation Details
The Student dataclass uses `field(init=False)` to prevent manual initialization of `login` and `id` attributes. The `__post_init__` method generates these values after the dataclass is initialized.

Key Features
Auto-generated login (first letter of name + surname)
Auto-generated random ID (15 lowercase letters)
`login` and `id` cannot be set manually
Raises TypeError when trying to set restricted fields
No custom `__str__` or `__repr__` required

Example Usage
```python
from new_student import Student

student = Student(name="Edward", surname="agle")
print(student)
# Student(name='Edward', surname='agle', active=True,
#         login='Eagle', id='ertbmeopapivruu')

# This raises TypeError
student = Student(name="Edward", surname="agle", id="toto")
# TypeError: Student.__init__() got an unexpected keyword argument 'id'
```

---

Installation

Prerequisites
- Python 3.10 or higher
- flake8 (for code style checking)

Setup
```bash
# Clone the repository
git clone <repository-url>

# Navigate to the project directory
cd training-piscine-python-day4

# Install flake8 (optional)
pip install flake8
```

---

 Usage

Running Individual Exercises

Exercise 00:
```bash
cd ex00
python tester.py
```

Exercise 01:
```bash
cd ex01
python tester.py
```

Exercise 02:
```bash
cd ex02
python tester.py
```

Exercise 03:
```bash
cd ex03
python tester.py
```

Running All Exercises
```bash
# From the root directory
python ex00/tester.py
python ex01/tester.py
python ex02/tester.py
python ex03/tester.py
```

---

Testing

xpected Outputs

Exercise 00:**
```
mean : 95.6
median : 42.0
quartile : [11.0, 64.0]
-----
std : 17982.70124086944
var : 323377543.9183673
-----
-----
ERROR
ERROR
ERROR
```

Exercise 01:**
```
9.0
81.0
6561.0
---
1.8371173070873836
3.056683336818703
30.42684786675409
```

Exercise 02:**
```
f()
g()
f()
Error: <function main.<locals>.g at 0x...> call too many times
f()
Error: <function main.<locals>.g at 0x...> call too many times
```

Exercise 03:**
```
Student(name='Edward', surname='agle', active=True, login='Eagle', id='ertbmeopapivruu')
---
Error: Student.__init__() got an unexpected keyword argument 'id'
```

---

Code Style

All code follows Python best practices and passes flake8 validation:

```bash
# Check individual files
flake8 ex00/statistics.py
flake8 ex01/in_out.py
flake8 ex02/callLimit.py
flake8 ex03/new_student.py

# Check all files
flake8 ex*/**.py
```

---

Project Structure

```
training-piscine-python-day4/
├── ex00/
│   ├── statistics.py
│   └── tester.py
├── ex01/
│   ├── in_out.py
│   └── tester.py
├── ex02/
│   ├── callLimit.py
│   └── tester.py
├── ex03/
│   ├── new_student.py
│   └── tester.py
└── README.md
```

---

Key Concepts

Closures
Used in Exercise 01 to maintain state between function calls without using global variables. The `nonlocal` keyword is essential for modifying variables in the outer scope.

Decorators
Used in Exercise 02 to wrap functions and add call-limiting functionality. This demonstrates the power of Python's decorator pattern.

Dataclasses
Used in Exercise 03 to create a clean, maintainable data structure with auto-generated fields. The `field(init=False)` parameter prevents manual initialization of certain attributes.

Statistical Calculations
Exercise 00 implements core statistical measures including quartiles using the median-of-halves method, which includes the median in both halves for odd-sized datasets.

---

Limitations and Considerations

1. ID Uniqueness: The `generate_id` function in Exercise 03 uses `random.choices()` which does not guarantee uniqueness. For production use, consider using `uuid.uuid4()`.

2. Quartile Calculation: Exercise 00 uses a specific quartile method. Different methods (e.g., percentile interpolation) may yield slightly different results.

3. Error Handling: The exercises handle basic error cases but may not cover all edge scenarios.

---

Author

Cdusmane

License

42School Luxembourg
