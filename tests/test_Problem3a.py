import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from src.Problem1c import UserType
from src.Problem2c import retrieve_record
from src.Problem3a import enrol_new_user, signup_user, choose_user_type
from src.Problem3b import load_common_passwords_file, COMMON_PASSWORDS_FILE

USERNAME = "CelinaYang"
PASSWORD = "F5&e8d2R!"
USER_TYPE = UserType.PREMIUM_CLIENT
COMMON_PASSWORD = "Sunshine1!"

OTHER_PASSWORD = "Oth3%99p"
USER_TYPE_CHOICE = str(USER_TYPE.get_id())

class TestEnrollment(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name,"passwd.txt")

    def tearDown(self):
        self.tmp.cleanup()

    # count file lines
    def count_lines(self):
        if not os.path.exists(self.path):
            return 0
        with open(self.path, encoding="utf-8") as f:
            return len(f.read().splitlines())

    # simulate signup to test certain aspects / components
    def simulate_signup(self, input, password):
        out = io.StringIO()
        with patch("builtins.input", side_effect=input), \
                patch("getpass.getpass", side_effect=password), \
                redirect_stdout(out):
            result = signup_user(self.path)
        return result, out.getvalue()

    # test enrollment adding new record
    def test_enrollment_adds_record(self):
        self.assertEqual(self.count_lines(), 0)

        error = enrol_new_user(USERNAME, PASSWORD, USER_TYPE, self.path)
        self.assertIsNone(error)
        self.assertEqual(self.count_lines(), 1)
        record = retrieve_record(USERNAME, self.path)
        self.assertIsNotNone(record)
        self.assertEqual(record.username, USERNAME)
        self.assertEqual(record.user_type, USER_TYPE)
        self.assertNotIn(PASSWORD, record.password_hash)

    # test if password is common and or weak
    def test_weak_common_password(self):
        passwords_file = load_common_passwords_file(COMMON_PASSWORDS_FILE)
        not_allowed_passwords = [
            "Short!1",
            "TooLongPassword112#",
            "all#lower!",
            "ALL#UPPER!",
            "NoDigits%",
            "NoSpec00",
            USERNAME,
            COMMON_PASSWORD,
        ]

        for password in passwords_file:
            not_allowed_passwords.append(password)

        for password in not_allowed_passwords:
            enrol = enrol_new_user(USERNAME, password, USER_TYPE, self.path)
            self.assertIsNotNone(enrol)

            self.assertEqual(self.count_lines(),0)

    # test if username already exists
    def test_duplicate_username(self):
        self.assertIsNone(enrol_new_user(USERNAME, PASSWORD, USER_TYPE, self.path))

        error_enrollment = enrol_new_user(USERNAME, OTHER_PASSWORD, UserType.FINANCIAL_ADVISOR, self.path)
        self.assertEqual(error_enrollment, "username already exists")
        self.assertEqual(self.count_lines(), 1)

        self.assertEqual(retrieve_record(USERNAME, self.path).user_type, USER_TYPE)

    # test if username is invalid
    def test_invalid_username(self):
        invalid_usernames = [
            "",
            "New User",
            "New:User",
            "New\tUser",
            "New\nUser"
        ]

        for username in invalid_usernames:
            error = enrol_new_user(username, PASSWORD, UserType.CLIENT, self.path)
            self.assertEqual(error, "invalid username")

        self.assertEqual(self.count_lines(), 0)

    # test if reentered password does not match
    def test_mismatch_password(self):
        result, output = self.simulate_signup([USERNAME, USER_TYPE_CHOICE], [PASSWORD, OTHER_PASSWORD])

        self.assertFalse(result)
        self.assertIn("passwords do not match", output)
        self.assertIsNone(retrieve_record(USERNAME, self.path))
        self.assertEqual(self.count_lines(), 0)

    # test menu choices
    def test_menu_choice(self):
        invalid_choices = ["0", "99", "-1", "a", "cat", ""]
        out = io.StringIO()

        with patch("builtins.input", side_effect=invalid_choices + [USER_TYPE_CHOICE]) as fake_input, \
                redirect_stdout(out):
            self.assertEqual(choose_user_type(), USER_TYPE)

        self.assertEqual(fake_input.call_count, len(invalid_choices) + 1)
        self.assertEqual(out.getvalue().count("invalid choice"), len(invalid_choices))

        result, output = self.simulate_signup([USERNAME, "99", USER_TYPE_CHOICE], [PASSWORD, PASSWORD])
        self.assertTrue(result)
        self.assertIn("invalid choice", output)
        self.assertEqual(retrieve_record(USERNAME, self.path).user_type, USER_TYPE)