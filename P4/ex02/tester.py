"""
Tester for Exercise 02: Call Limit Decorator
"""

from callLimit import callLimit

def main() -> None:
    """Test the call limit decorator."""
    @callLimit(3)
    def f() -> None:
        print("f()")
    
    @callLimit(1)
    def g() -> None:
        print("g()")
    
    for i in range(3):
        f()
        g()

if __name__ == "__main__":
    main()
