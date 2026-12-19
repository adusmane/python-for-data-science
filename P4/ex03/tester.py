"""
Tester for Exercise 03: Student Dataclass
"""

from new_student import Student

def main() -> None:
    """Test the Student dataclass."""
    try:
        student = Student(name="Edward", surname="agle")
        print(student)
    except Exception as e:
        print(f"Error: {e}")
    
    print("---")
    
    # This should raise TypeError
    try:
        student = Student(name="Edward", surname="agle", id="toto")
        print(student)
    except TypeError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
