import os
from sapling import DecorativeSapling, FruitSapling
from abc import ABC, abstractmethod
from exceptions import FileError, SaplingException

class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def read_saplings(self):
        if not os.path.exists(self.filename):
            raise FileError(f"File not found: {self.filename}")

        saplings = []
        with open(self.filename, 'r') as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) < 2:
                    continue
                name, sapling_type = parts[:2]
                if sapling_type == "Decorative":
                    is_coniferous = parts[2].lower() == "true"
                    saplings.append(DecorativeSapling(name, is_coniferous))
                elif sapling_type == "Fruit":
                    saplings.append(FruitSapling(name))
                else:
                    raise SaplingException(f"Unknown sapling type: {sapling_type}")
        return saplings

    def write_saplings(self, saplings):
        try:
            with open(self.filename, 'w') as file:
                for sapling in saplings:
                    if isinstance(sapling, DecorativeSapling):
                        file.write(f"{sapling.get_name()} Decorative {str(sapling.is_conifer()).lower()}\n")
                    elif isinstance(sapling, FruitSapling):
                        file.write(f"{sapling.get_name()} Fruit\n")
        except IOError:
            raise FileError("Failed to write to file.")
