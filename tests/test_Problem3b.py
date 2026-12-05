import os
import tempfile
import unittest

from src.Problem3b import (password_checker, load_common_passwords_file, COMMON_PASSWORDS_FILE, MIN_LENGTH, MAX_LENGTH,
                           ALLOWED_SPECIAL_CHARACTERS)

USERNAME = "CelinaYang"
COMMON_PASSWORD = "Sunshine1!"

class TestPasswordChecker(unittest.TestCase):

    # test valid password
    def test_valid_password_passes(self):
        valid_passwords = [
            "F5&e8d2R!",        # typical valid password
            "Abcdef1!",         # exactly MIN_LENGTH (8)
            "Abcdefghi12!",     # exactly MAX_LENGTH (12)
        ]
        # every allowed special character is accepted
        for special in ALLOWED_SPECIAL_CHARACTERS:
            valid_passwords.append(f"Abcdef1{special}")

        for password in valid_passwords:
            with self.subTest(password=password):
                self.assertIsNone(password_checker(USERNAME, password))

        self.assertEqual(len("Abcdef1!"), MIN_LENGTH)
        self.assertEqual(len("Abcdefghi12!"), MAX_LENGTH)

    # test if password length if betwen 8 to 12 characters long
    def test_out_of_bound_length(self):
        out_of_bound = [
            "",
            "Abcde1!",
            "Abcdefghij12!",
        ]

        for password in out_of_bound:
            with self.subTest(password=password):
                error = password_checker(USERNAME, password)
                self.assertEqual(error, f"password must be between {MIN_LENGTH} and {MAX_LENGTH}")

    # test failing password criteria
    def test_failing_criteria(self):
        failing = {
            "abcdef1!": "password needs uppercase",
            "ABCDEF1!": "password needs lowercase",
            "Abcdefg!": "password needs a digit",
            "Abcdefg1": "password needs a valid special character",
        }

        for password, expected_error in failing.items():
            with self.subTest(password=password):
                self.assertEqual(password_checker(USERNAME, password), expected_error)

    # test special characters
    def test_special_character_not_allowed(self):
        not_allowed = ["^", "~", "?", "-", "_", "+", "=", " ", "("]

        for special in not_allowed:
            password = f"Abcdef1{special}"
            with self.subTest(password=password):
                self.assertNotIn(special, ALLOWED_SPECIAL_CHARACTERS)
                self.assertEqual(password_checker(USERNAME, password),
                                 "password needs a valid special character")

    # test if username and password match and password strongness
    def test_username_or_common_password(self):
        # password equal to the username (case-insensitive) is rejected
        username = "Celina#Y1"
        for password in [username, username.lower(), username.upper()]:
            with self.subTest(password=password):
                self.assertEqual(password_checker(username, password),
                                 "password must not be same as username")

        self.assertIn(COMMON_PASSWORD, load_common_passwords_file(COMMON_PASSWORDS_FILE)) # reject since in common_weak_passwords.txt
        self.assertEqual(password_checker(USERNAME, COMMON_PASSWORD), "password is too common or weak")

if __name__ == "__main__":
    unittest.main()
