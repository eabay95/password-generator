import unittest
import string
from password_generator import PasswordGenerator


class TestPasswordGenerator(unittest.TestCase):

    def setUp(self):
        self.generator = PasswordGenerator()

    def test_default_length(self):
        self.assertEqual(len(self.generator.generate()), 16)

    def test_custom_length(self):
        self.assertEqual(len(self.generator.generate(length=32)), 32)

    def test_contains_uppercase(self):
        password = self.generator.generate()
        self.assertTrue(any(c.isupper() for c in password))

    def test_contains_lowercase(self):
        password = self.generator.generate()
        self.assertTrue(any(c.islower() for c in password))

    def test_contains_digits(self):
        password = self.generator.generate()
        self.assertTrue(any(c.isdigit() for c in password))

    def test_contains_symbols(self):
        password = self.generator.generate()
        self.assertTrue(any(c in string.punctuation for c in password))

    def test_no_uppercase(self):
        password = self.generator.generate(uppercase=False)
        self.assertFalse(any(c.isupper() for c in password))

    def test_no_lowercase(self):
        password = self.generator.generate(lowercase=False)
        self.assertFalse(any(c.islower() for c in password))

    def test_no_digits(self):
        password = self.generator.generate(digits=False)
        self.assertFalse(any(c.isdigit() for c in password))

    def test_no_symbols(self):
        password = self.generator.generate(symbols=False)
        self.assertFalse(any(c in string.punctuation for c in password))

    def test_only_digits(self):
        password = self.generator.generate(
            uppercase=False,
            lowercase=False,
            digits=True,
            symbols=False,
        )
        self.assertTrue(password.isdigit())

    def test_only_uppercase(self):
        password = self.generator.generate(
            uppercase=True,
            lowercase=False,
            digits=False,
            symbols=False,
        )
        self.assertTrue(all(c in string.ascii_uppercase for c in password))

    def test_minimum_length(self):
        self.assertEqual(len(self.generator.generate(length=4)), 4)

    def test_length_too_short(self):
        with self.assertRaises(ValueError):
            self.generator.generate(length=3)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            self.generator.generate(length=0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            self.generator.generate(length=-5)

    def test_no_character_types(self):
        with self.assertRaises(ValueError):
            self.generator.generate(
                uppercase=False,
                lowercase=False,
                digits=False,
                symbols=False,
            )

    def test_large_password(self):
        self.assertEqual(len(self.generator.generate(length=1024)), 1024)


if __name__ == "__main__":
    unittest.main()