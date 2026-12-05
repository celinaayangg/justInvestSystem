import os
import stat
import unittest
import tempfile

from src.Problem1c import UserType
from src.Problem2c import (retrieve_record, add_record, verify_password, FIELD_SEPARATOR, read_hash, FILE_MODE,
                           HASH_SEPARATOR, ITERATIONS, SALT, HASH)

USERNAME = "CelinaYang"
PASSWORD = "F5&e8d2R!"
USER_TYPE = UserType.PREMIUM_CLIENT

class TestPasswordFile(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "passwd.txt")

    def tearDown(self):
        self.tmp.cleanup()

    def read_lines(self):
        with open(self.path, encoding="utf-8") as f:
            return f.read().splitlines()

    def stored_hash(self, username=USERNAME):
        return retrieve_record(username, self.path).password_hash

    # test adding and retrieving record from password file
    def test_record(self):
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)
        record = retrieve_record(USERNAME, self.path)
        self.assertIsNotNone(record)
        self.assertEqual(record.username, USERNAME)
        self.assertEqual(record.user_type, USER_TYPE)
        self.assertEqual(len(self.read_lines()), 1)

    # test correct password
    def test_correct_password_verifies(self):
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)
        self.assertTrue(verify_password(PASSWORD, self.stored_hash()))

    # test incorrect password
    def test_wrong_password_fails(self):
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)
        stored = self.stored_hash()
        wrong_passwords = {
            "Other#Pass2",
            "PASSWORD".lower(),
            "",
        }

        for password in wrong_passwords:
            self.assertFalse(verify_password(password, stored))

    # test if username exists already
    def test_duplicate_username_fails(self):
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)
        with self.assertRaises(ValueError):
            add_record(USERNAME, "Other#Pass2", UserType.CLIENT, self.path)
        self.assertEqual(len(self.read_lines()), 1)
        self.assertEqual(retrieve_record(USERNAME, self.path).user_type, USER_TYPE)

    # test invalid username
    def test_invalid_usernames_fail(self):
        invalid_usernames = {
            "",
            "Test User",
            "Test" + FIELD_SEPARATOR + "User",
        }
        for invalid in invalid_usernames:
            with self.assertRaises(ValueError):
                add_record(invalid, PASSWORD, USER_TYPE, self.path)
        self.assertFalse(os.path.exists(self.path)) # nothing written

    # test invalid user type
    def test_invalid_user_type_fails(self):
        for user_type in ["CLIENT", None]:
            with self.assertRaises(ValueError):
                add_record(USERNAME, PASSWORD, user_type, self.path)

    # test same password
    def test_same_password_gives_different_salt_and_hash(self):
        add_record("UserOne", PASSWORD, USER_TYPE, self.path)
        add_record("UserTwo", PASSWORD, USER_TYPE, self.path)
        _, _, salt1, digest1 = read_hash(self.stored_hash("UserOne"))
        _, _, salt2, digest2 = read_hash(self.stored_hash("UserTwo"))
        self.assertNotEqual(salt1, salt2)
        self.assertNotEqual(digest1, digest2)

    # test password hash format
    def test_password_hash_has_right_format(self):
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)
        stored = self.stored_hash()
        self.assertEqual(len(stored.split(HASH_SEPARATOR)), 4)
        algorithm, iterations, salt, digest = read_hash(stored)
        self.assertEqual(algorithm, "pbkdf2_sha256")
        self.assertEqual(iterations, ITERATIONS)
        self.assertEqual(len(salt), SALT)
        self.assertEqual(len(digest), HASH)
        self.assertNotIn(PASSWORD, self.read_lines()[0])

    # test unknown user
    def test_unknown_user_returns_none(self):
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)
        self.assertIsNone(retrieve_record("NoSuchUser", self.path))
        self.assertIsNone(retrieve_record(USERNAME.lower(), self.path))
        self.assertIsNone(retrieve_record(USERNAME.upper(), self.path))

    # testing file permission
    @unittest.skipIf(os.name == "nt", "POSIX file permissions only")
    def test_file_created_in_0600_mode(self):
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)
        self.assertEqual(stat.S_IMODE(os.stat(self.path).st_mode), FILE_MODE)
        self.assertEqual(FILE_MODE, 0o600)


if __name__ == "__main__":
    unittest.main()
