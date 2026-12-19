class calculator:
    """Calculator class for vector operations with scalar"""
    
    def __init__(self, vector):
        """Constructor for calculator class"""
        self.vector = vector
    
    def __add__(self, scalar) -> None:
        """Add scalar to each element of vector"""
        self.vector = [x + scalar for x in self.vector]
        print(self.vector)
    
    def __mul__(self, scalar) -> None:
        """Multiply each element of vector by scalar"""
        self.vector = [x * scalar for x in self.vector]
        print(self.vector)
    
    def __sub__(self, scalar) -> None:
        """Subtract scalar from each element of vector"""
        self.vector = [x - scalar for x in self.vector]
        print(self.vector)
    
    def __truediv__(self, scalar) -> None:
        """Divide each element of vector by scalar"""
        if scalar == 0:
            raise ZeroDivisionError("Division by zero is not allowed")
        self.vector = [x / scalar for x in self.vector]
        print(self.vector)
