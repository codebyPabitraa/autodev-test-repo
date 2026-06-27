import unittest
from src.api.endpoints import validate_input

class TestInputValidation(unittest.TestCase):
    def test_valid_input(self):
        self.assertTrue(validate_input({"key": "value"}))
    def test_invalid_input(self):
        self.assertFalse(validate_input({"key": None}))
    def test_missing_input(self):
        self.assertFalse(validate_input({}))
if __name__ == '__main__':
    unittest.main()