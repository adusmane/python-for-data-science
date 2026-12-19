"""
This module defines a Student dataclass with auto-generated attributes.
"""

import random
import string
from dataclasses import dataclass, field


def generate_id() -> str:
    """
    Creates a random string of 15 lowercase letters.
    
    Returns:
        A random 15-character string
    """
    return "".join(random.choices(string.ascii_lowercase, k=15))


@dataclass
class Student:
    """
    Represents a student with automatically generated login and ID.
    
    The login is created from the first letter of name and the surname.
    The ID is a random string generated automatically.
    Neither login nor ID can be set manually.
    
    Attributes:
        name: Student's first name
        surname: Student's last name
        active: Whether the student is active (default True)
        login: Auto-generated from name and surname
        id: Auto-generated random identifier
    """
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    id: str = field(init=False)
    
    def __post_init__(self) -> None:
        """
        Creates the login and ID after the dataclass is initialized.
        """
        self.login = self.name[0].upper() + self.surname
        self.id = generate_id()


def main() -> None:
    """Demonstrate the Student dataclass usage."""
    student = Student(name="Edward", surname="agle")
    print(student)
    
    # This will automatically raise TypeError because id is not in __init__
    try:
        student = Student(name="Edward", surname="agle", id="toto")
        print(student)
    except TypeError as e:
        print(f"Caught error: {e}")


if __name__ == "__main__":
    main()
