"""
This module provides a decorator that limits function call counts.
"""

from typing import Any, Callable


def callLimit(limit: int) -> Callable:
    """
    Creates a decorator that restricts how many times a function can be called.
    
    Args:
        limit: Maximum number of allowed calls
    
    Returns:
        A decorator function
    """
    call_count = 0
    
    def make_limiter(func: Callable) -> Callable:
        """
        Wraps a function with call count limiting logic.
        
        Args:
            func: The function to limit
    
        Returns:
            The wrapped function
        """
        def limited_func(*args: Any, **kwargs: Any) -> Any:
            """
            Executes the wrapped function only if under the call limit.
            
            Args:
                *args: Positional arguments
                **kwargs: Keyword arguments
            
            Returns:
                The function result or None if limit exceeded
            """
            nonlocal call_count
            if call_count >= limit:
                print(f"Error: {func} call too many times")
                return None
            call_count += 1
            return func(*args, **kwargs)
        
        return limited_func
    
    return make_limiter


def main() -> None:
    """Test the call limit decorator with sample functions."""
    @callLimit(3)
    def f() -> None:
        print("f()")
    
    @callLimit(1)
    def g() -> None:
        print("g()")
    
    for _ in range(3):
        f()
        g()


if __name__ == "__main__":
    main()
