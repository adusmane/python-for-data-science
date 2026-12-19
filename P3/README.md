Project Overview
This project is part of the Python for Data Science training piscine. 42 School Luxembourg

The goal is to understand and implement Object-Oriented Programming concepts in Python using Game of Thrones characters as examples.

Project Structure

.
├── ex00/                  # Exercise 00 - GOT S1E9
│   ├── S1E9.py           # Abstract Character class and Stark class
│   └── tester.py         # Test file for exercise 00
├── ex01/                  # Exercise 01 - GOT S1E7
│   ├── S1E9.py           # Copied from exercise 00
│   ├── S1E7.py           # Baratheon and Lannister classes
│   └── tester.py         # Test file for exercise 01
├── ex02/                  # Exercise 02 - DiamondTrap
│   ├── S1E9.py           # Copied from exercise 00
│   ├── S1E7.py           # Copied from exercise 01
│   ├── DiamondTrap.py    # King class with multiple inheritance
│   └── tester.py         # Test file for exercise 02
├── ex03/                  # Exercise 03 - Calculate my vector
│   ├── ft_calculator.py  # Calculator class for vector operations
│   └── tester.py         # Test file for exercise 03
└── ex04/                  # Exercise 04 - Calculate my dot product
    ├── ft_calculator.py  # Calculator class with static methods
    └── tester.py         # Test file for exercise 04
Exercises
Exercise 00: GOT S1E9
Objective: Create an abstract class Character and a concrete class Stark that inherits from it.

Key Concepts:
Abstract Base Classes (ABC)
Inheritance
Method overriding
Docstrings

Files: S1E9.py, tester.py

python
Usage example
from S1E9 import Stark
ned = Stark("Ned")
print(ned.is_alive)  # True
ned.die()
print(ned.is_alive)  # False
Exercise 01: GOT S1E7
Objective: Create two families (Baratheon and Lannister) that inherit from Character.

Key Concepts:

Multiple inheritance

__str__ and __repr__ methods

Class methods (@classmethod)

Chain creation of characters

Files: S1E7.py, tester.py

python
Usage example
from S1E7 import Baratheon, Lannister
robert = Baratheon("Robert")
print(robert)  # Vector: ('Baratheon', 'brown', 'dark')
Exercise 02: Now it's weird!
Objective: Create King class that inherits from both Baratheon and Lannister.

Key Concepts:

Diamond problem

C3 Linearization (Method Resolution Order)

Property getters and setters

Files: DiamondTrap.py, tester.py

python
Usage example
from DiamondTrap import King
joffrey = King("Joffrey")
joffrey.set_eyes("blue")
print(joffrey.get_eyes())  # blue
Exercise 03: Calculate my vector
Objective: Create a calculator class for vector operations with scalars.

Key Concepts:

Magic methods (__add__, __mul__, __sub__, __truediv__)

Vector operations

Exception handling (division by zero)

Files: ft_calculator.py, tester.py

python
Usage example
from ft_calculator import calculator
v = calculator([1.0, 2.0, 3.0])
v + 5  # [6.0, 7.0, 8.0]
Exercise 04: Calculate my dot product
Objective: Create a calculator class with static methods for vector operations.

Key Concepts:

Static methods (@staticmethod)

Dot product calculation

Vector addition and subtraction

Files: ft_calculator.py, tester.py

python
Usage example
from ft_calculator import calculator
a = [5, 10, 2]
b = [2, 4, 3]
calculator.dotproduct(a, b)  # Dot product is: 56
Requirements
Python 3.10

flake8 (for code style checking)

No external libraries required

Getting Started
Installation
Clone the repository:

bash
git clone <your-repository-url>
cd <project-directory>
Install flake8 for code style checking:

bash
pip install flake8
alias norminette=flake8
Running Tests
Run each exercise's test file:

bash
Exercise 00
cd ex00 && python3 tester.py

Exercise 01
cd ex01 && python3 tester.py

Exercise 02
cd ex02 && python3 tester.py

Exercise 03
cd ex03 && python3 tester.py

Exercise 04
cd ex04 && python3 tester.py
Code Style Check
bash
Check all Python files
flake8 ex00/*.py ex01/*.py ex02/*.py ex03/*.py ex04/*.py

Code Guidelines
All classes and methods must have docstrings

No global variables

No wildcard imports (from module import *)

Each file must have a main() function

Each file must have if __name__ == "__main__": block

Expected Outputs
Exercise 00

{'first_name': 'Ned', 'is_alive': True}
True
False
Class representing a Stark character
Constructor for Stark class
Method to change health state from True to False
---
{'first_name': 'Lyanna', 'is_alive': False}
Exercise 01

{'first_name': 'Robert', 'is_alive': True, 'family_name': 'Baratheon', 'eyes': 'brown', 'hairs': 'dark'}
<bound method Baratheon.__str__ of Vector: ('Baratheon', 'brown', 'dark')>
<bound method Baratheon.__repr__ of Vector: ('Baratheon', 'brown', 'dark')>
True
False
Representing the Baratheon family.
---
{'first_name': 'Cersei', 'is_alive': True, 'family_name': 'Lannister', 'eyes': 'blue', 'hairs': 'light'}
<bound method Lannister.__str__ of Vector: ('Lannister', 'blue', 'light')>
True
---
Name : ('Jaine', 'Lannister'), Alive : True
Exercise 02
text
{'first_name': 'Joffrey', 'is_alive': True, 'family_name': 'Baratheon', 'eyes': 'brown', 'hairs': 'dark'}
blue
light
{'first_name': 'Joffrey', 'is_alive': True, 'family_name': 'Baratheon', 'eyes': 'blue', 'hairs': 'light'}
Exercise 03
text
[5.0, 6.0, 7.0, 8.0, 9.0, 10.0]
---
[0.0, 5.0, 10.0, 15.0, 20.0, 25.0]
---
[5.0, 10.0, 15.0]
[1.0, 2.0, 3.0]
Exercise 04
text
Dot product is: 56
Add Vector is : [7.0, 14.0, 5.0]
Sous Vector is: [3.0, 6.0, -1.0]


Key Learnings
Abstract Base Classes and their usage

Single and multiple inheritance in Python

Method Resolution Order (C3 Linearization)

Magic methods (__str__, __repr__, __add__, etc.)

Class methods and static methods

Vector operations in Python

Proper code documentation

Author
Student at 42 - Cdusmane

Date
August 2026

License
This project is for educational purposes only. 42 School Luxembourg
