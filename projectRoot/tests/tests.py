import unittest
from check_pwd import check_pwd

class CheckPwdTests(unittest.TestCase):
    pass

class CheckPwdTests(unittest.TestCase):
    def test_empty_string_reject(self):
        self.assertFalse(check_pwd(""))

    def test_length_below_min(self):
        self.assertFalse(check_pwd("N@ruto1"))


if __name__ == "__main__":
    unittest.main()
