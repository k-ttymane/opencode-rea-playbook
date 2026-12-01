import unittest
from config import effective_limit

class ConfigTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(effective_limit({}), 20)
    def test_positive(self):
        self.assertEqual(effective_limit({'limit': 3}), 3)
    def test_explicit_zero(self):
        self.assertEqual(effective_limit({'limit': 0}), 0)

if __name__ == '__main__':
    unittest.main()
