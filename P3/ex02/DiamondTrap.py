from S1E7 import Baratheon, Lannister

class King(Baratheon, Lannister):
    """Class representing King Joffrey Baratheon - the false king"""
    
    def __init__(self, first_name, is_alive=True):
        """Constructor for King class"""
        self.first_name = first_name
        self.is_alive = is_alive
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "dark"
    
    def set_eyes(self, color):
        """Set the eye color of the king"""
        self.eyes = color
    
    def set_hairs(self, color):
        """Set the hair color of the king"""
        self.hairs = color
    
    def get_eyes(self):
        """Get the eye color of the king"""
        return self.eyes
    
    def get_hairs(self):
        """Get the hair color of the king"""
        return self.hairs
