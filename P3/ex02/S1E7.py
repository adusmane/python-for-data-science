from S1E9 import Character

class Baratheon(Character):
    """Representing the Baratheon family."""
    
    def __init__(self, first_name, is_alive=True):
        """Constructor for Baratheon class"""
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"
    
    def __str__(self):
        """String representation of Baratheon"""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"
    
    def __repr__(self):
        """Representation of Baratheon"""
        return self.__str__()


class Lannister(Character):
    """Representing the Lannister family."""
    
    def __init__(self, first_name, is_alive=True):
        """Constructor for Lannister class"""
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"
    
    def __str__(self):
        """String representation of Lannister"""
        return f"Vector: ('{self.family_name}', '{self.eyes}', '{self.hairs}')"
    
    def __repr__(self):
        """Representation of Lannister"""
        return self.__str__()
    
    @classmethod
    def create_lannister(cls, first_name, is_alive):
        """Class method to create a Lannister character in a chain"""
        return cls(first_name, is_alive)
