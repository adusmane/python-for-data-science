from abc import ABC, abstractmethod

class Character(ABC):
    """Abstract class representing a character in Game of Thrones"""
    
    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """Constructor for Character class"""
        self.first_name = first_name
        self.is_alive = is_alive
    
    def die(self):
        """Method to change health state from True to False"""
        self.is_alive = False


class Stark(Character):
    """Class representing a Stark character"""
    
    def __init__(self, first_name, is_alive=True):
        """Constructor for Stark class"""
        self.first_name = first_name
        self.is_alive = is_alive
