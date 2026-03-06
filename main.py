from menu import Menu
import unittest

if __name__ == "__main__":
    DEBUG = True

    if DEBUG:
        test_suite = unittest.defaultTestLoader.discover('.', pattern="test_sapling.py")
        runner = unittest.TextTestRunner()
        result = runner.run(test_suite)
    else:
        menu = Menu()
        menu.display_menu()

#python -m unittest test_sapling.py