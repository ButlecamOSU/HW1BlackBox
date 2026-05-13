"""This module contains unit tests for the check_pwd function."""

import unittest
from check_pwd import check_pwd
class CheckPwdTests(unittest.TestCase):
    """TestCase covering password validation rules."""

    def test_empty_string_reject(self):
        """Rejects empty passwords."""
        self.assertFalse(check_pwd(""))

    def test_length_below_min(self):
        """Rejects passwords shorter than 8 characters."""
        self.assertFalse(check_pwd("N@ruto1"))

    def test_above_max_length(self):
        """Rejects passwords longer than 20 characters."""
        self.assertFalse(check_pwd("Dr@g0nBallZ0123456789"))

    def test_requires_lowercase(self):
        """Rejects passwords without lowercase letters."""
        self.assertFalse(check_pwd("N@RUTO123"))

    def test_for_uppercase(self):
        """Rejects passwords without uppercase letters."""
        self.assertFalse(check_pwd("n@ruto123"))

    def test_for_digit(self):
        """Rejects passwords without digits."""
        self.assertFalse(check_pwd("milkyW@y"))

    def test_for_specific_characters(self):
        """Rejects passwords without allowed symbols."""
        self.assertFalse(check_pwd("M1lkyWay"))
        self.assertFalse(check_pwd("M1lkyWay?"))

    def test_white_space_rejection(self):
        """Rejects passwords with whitespace."""
        self.assertFalse(check_pwd("M1lky W@y"))
        self.assertFalse(check_pwd(" M1lkyW@y"))
        self.assertFalse(check_pwd("M1lkyW@y "))

    def test_unicode_not_counting_ascii(self):
        """Rejects passwords with non-ASCII characters."""
        self.assertFalse(check_pwd("Åa1~bbPb"))


if __name__ == "__main__":
    unittest.main()
