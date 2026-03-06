import unittest
from sapling import Sapling, DecorativeSapling, FruitSapling, SaplingException


class TestSapling(unittest.TestCase):

    def test_decorative_sapling_creation(self):
        """Test creation of a decorative sapling"""
        sapling = DecorativeSapling("Pine", False)
        self.assertEqual(sapling.get_name(), "Pine", "Decorative sapling name mismatch")
        self.assertTrue(sapling.is_conifer(), "Decorative sapling conifer status mismatch")
        self.assertEqual(sapling.get_type(), "Decorative", "Decorative sapling type mismatch")

    def test_fruit_sapling_creation(self):
        """Test creation of a fruit sapling"""
        sapling = FruitSapling("Apple Tree")
        self.assertEqual(sapling.get_name(), "Apple Tree", "Fruit sapling name mismatch")
        # Fruit saplings do not have conifer status by default
        self.assertEqual(sapling.get_type(), "Fruit", "Fruit sapling type mismatch")

    def test_invalid_sapling_name(self):
        """Test that a sapling cannot have an empty name"""
        with self.assertRaises(SaplingException):
            FruitSapling("")  # Should raise SaplingException for invalid name

    def test_decorative_sapling_is_conifer(self):
        """Test coniferous status of decorative sapling"""
        coniferous = DecorativeSapling("Spruce", True)
        non_coniferous = DecorativeSapling("Maple", False)
        self.assertTrue(coniferous.is_conifer(), "Expected Spruce to be coniferous")
        self.assertFalse(non_coniferous.is_conifer(), "Expected Maple to be non-coniferous")

    def test_sapling_polymorphism(self):
        """Test polymorphism by treating all saplings as base class Sapling"""
        saplings = [
            DecorativeSapling("Pine", True),
            FruitSapling("Cherry Tree"),
        ]
        types = [sapling.get_type() for sapling in saplings]
        self.assertEqual(types, ["Decorative", "Fruit"], "Polymorphism type mismatch")

    def test_edge_case_empty_name(self):
        """Test edge case for an empty sapling name"""
        with self.assertRaises(SaplingException):
            DecorativeSapling("", True)  # Should raise SaplingException

    def test_unexpected_input_in_is_conifer(self):
        """Test unexpected input for is_conifer"""
        # This test checks if the constructor raises an exception for non-boolean `is_conifer`
        with self.assertRaises(SaplingException):
            DecorativeSapling("Invalid", "not_a_boolean")  # Should raise SaplingException

