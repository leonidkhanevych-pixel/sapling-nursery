from exceptions import FileError, NotNumberException, OverflowException, SaplingException
from sapling import Sapling, DecorativeSapling, FruitSapling
from filemanager import FileManager

# Nursery Class
class Nursery:
    def __init__(self):
        self.saplings = []
        self.selected_saplings = []

    def add_sapling_to_nursery(self, sapling):
        if sapling is None:
            raise SaplingException("Cannot add null sapling.")
        self.saplings.append(sapling)

    def load_saplings(self, file_manager):
        try:
            self.saplings = file_manager.read_saplings()
        except FileError as e:
            print(e)

    def save_saplings(self, file_manager):
        try:
            file_manager.write_saplings(self.saplings)
        except FileError as e:
            print(e)

    def input_new_sapling(self):
        try:
            name = input("Enter sapling name: ")
            if not name:
                raise SaplingException("Sapling name cannot be empty.")

            sapling_type = input("Enter sapling type (Fruit/Decorative): ")
            if sapling_type == "Decorative":
                is_coniferous = input("Is it coniferous? (1 for Yes, 0 for No): ")
                if is_coniferous not in ["0", "1"]:
                    raise OverflowException(f"Invalid input for coniferous value: {is_coniferous}")
                self.add_sapling_to_nursery(DecorativeSapling(name, bool(int(is_coniferous))))
            elif sapling_type == "Fruit":
                self.add_sapling_to_nursery(FruitSapling(name))
            else:
                raise SaplingException(f"Invalid sapling type: {sapling_type}")
        except SaplingException as e:
            print(e)

    def start_selection(self):
        try:
            if not self.saplings:
                raise SaplingException("No saplings available to select from.")

            print("Available saplings:")
            for i, sapling in enumerate(self.saplings, 1):
                print(f"{i}. {sapling.get_name()} ({sapling.get_type()})")

            while True:
                choice = input("Enter sapling number to select (0 to finish): ")
                if not choice.isdigit():
                    raise NotNumberException(f"Invalid input: {choice}")

                choice = int(choice)
                if choice == 0:
                    break

                if 1 <= choice <= len(self.saplings):
                    self.selected_saplings.append(self.saplings[choice - 1])
                else:
                    raise OverflowException(f"Choice out of range: {choice}")
        except SaplingException as e:
            print(e)
        except NotNumberException as e:
            print(e)

    def count_fruit_saplings(self):
        if not self.selected_saplings:
            print("No saplings selected to count.")
            return 0

        return sum(1 for s in self.selected_saplings if isinstance(s, FruitSapling))

    def count_decorative_conifers(self):
        if not self.selected_saplings:
            print("No saplings selected to calculate percentage.")
            return 0.0

        conifer_count = sum(1 for s in self.selected_saplings if isinstance(s, DecorativeSapling) and s.is_conifer())
        decorative_count = sum(1 for s in self.selected_saplings if isinstance(s, DecorativeSapling))

        if decorative_count == 0:
            return 0.0

        return (conifer_count / decorative_count) * 100
