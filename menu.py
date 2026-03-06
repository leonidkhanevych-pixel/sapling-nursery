from exceptions import NotNumberException, OverflowException, SaplingException
from nursery import Nursery
from filemanager import FileManager

# Menu Class
class Menu:
    def __init__(self):
        self.nursery = Nursery()
        self.file_manager = FileManager("saplings.txt")

    def display_menu(self):
        self.nursery.load_saplings(self.file_manager)

        while True:
            print("\n1. Add new sapling")
            print("2. Select saplings")
            print("3. Count fruit saplings")
            print("4. Calculate decorative conifers percentage")
            print("5. Exit")

            choice = input("Enter choice: ")

            try:
                if not choice.isdigit():
                    raise NotNumberException(f"Invalid input: {choice}")

                choice = int(choice)

                if choice < 1 or choice > 5:
                    raise OverflowException(f"Choice out of range: {choice}")

                if choice == 1:
                    self.nursery.input_new_sapling()
                    self.nursery.save_saplings(self.file_manager)
                elif choice == 2:
                    self.nursery.start_selection()
                elif choice == 3:
                    print(f"Fruit saplings count: {self.nursery.count_fruit_saplings()}")
                elif choice == 4:
                    print(f"Decorative conifers percentage: {self.nursery.count_decorative_conifers()}%")
                elif choice == 5:
                    break
            except SaplingException as e:
                print(e)
