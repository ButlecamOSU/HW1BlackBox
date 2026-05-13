import unittest
from check_pwd import check_pwd

class CheckPwdTests(unittest.TestCase):
    pass

class CheckPwdTests(unittest.TestCase):
    def test_empty_string_reject(self):
        self.assertFalse(check_pwd(""))

    def test_length_below_min(self):
        self.assertFalse(check_pwd("N@ruto1"))

    def test_above_max_length(self):
        self.assertFalse(check_pwd("Dr@g0nBallZ0123456789"))

    def test_requires_lowercase(self):
        self.assertFalse(check_pwd("N@RUTO123"))

    def test_for_uppercase(self):
        self.assertFalse(check_pwd("n@ruto123"))
    
    def test_for_digit(self):
        self.assertFalse(check_pwd("milkyW@y"))
    
    def test_for_specific_characters(self):
        self.assertFalse(check_pwd("M1lkyWay"))
        self.assertFalse(check_pwd("M1lkyWay?"))
        
    def test_white_space_rejection(self):
        self.assertFalse(check_pwd("M1lky W@y"))
        self.assertFalse(check_pwd(" M1lkyW@y"))
        self.assertFalse(check_pwd("M1lkyW@y "))
        
    def test_unicode_not_counting_ascii(self):
        self.assertFalse(check_pwd("Åa1~bbPb"))

if __name__ == "__main__":
    unittest.main()
