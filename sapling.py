from abc import ABC, abstractmethod
from exceptions import SaplingException
class Sapling(ABC):
    def __init__(self, name):
        if not name:
            raise SaplingException("Sapling name cannot be empty.")
        self.name = name

    @abstractmethod
    def get_type(self):
        pass

    def get_name(self):
        return self.name

class FruitSapling(Sapling):
    def get_type(self):
        return "Fruit"

class DecorativeSapling(Sapling):
    def __init__(self, name, is_coniferous):
        super().__init__(name)
        if not isinstance(is_coniferous, bool):
            raise SaplingException("Coniferous value must be a boolean.")
        self.is_coniferous = is_coniferous

    def get_type(self):
        return "Decorative"

    def is_conifer(self):
        return self.is_coniferous
