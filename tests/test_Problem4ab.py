import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import time
from unittest.mock import patch

from src.Problem1c import AccessControl, Operation, UserType
from src.Problem2c import add_record
from src.Problem4a import login, MAX_ATTEMPTS
from src.Problem4b import available_operations, session

USERNAME = "CelinaYang"
PASSWORD = "F5&e8d2R!"
USER_TYPE = UserType.PREMIUM_CLIENT
WRONG_PASSWORD = "Wr0ng#Pass"

TELLER_USERNAME = "AlexMartin"
TELLER_PASSWORD = "T3ller#Pw"

OP = Operation

# what each user type should be able to do (from the justInvest access control policy)
EXPECTED_OPERATIONS = {
    UserType.CLIENT: {OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO,
                      OP.VIEW_FINANCIAL_ADVISOR_CONTACT_INFO},
    UserType.PREMIUM_CLIENT: {OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO,
                              OP.VIEW_FINANCIAL_ADVISOR_CONTACT_INFO,
                              OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_FINANCIAL_PLANNER_CONTACT_INFO},
    UserType.FINANCIAL_ADVISOR: {OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO,
                                 OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_PRIVATE_CONSUMER_INSTRUMENTS},
    UserType.FINANCIAL_PLANNER: {OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO,
                                 OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_MONEY_MARKET_INSTRUMENTS,
                                 OP.VIEW_PRIVATE_CONSUMER_INSTRUMENTS},
    UserType.TELLER: {OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO},
}


# fake clock so tests don't depend on the real time of day
def fixed_clock(hour, minute=0):
    return lambda: time(hour, minute)


NOON = fixed_clock(12)


class TestLogin(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "passwd.txt")
        self.access_control = AccessControl()
        add_record(USERNAME, PASSWORD, USER_TYPE, self.path)

    def tearDown(self):
        self.tmp.cleanup()

    # simulate typing at the login screen; returns (user or None, printed output, input mock)
    def simulate_login(self, usernames, passwords, clock=NOON):
        out = io.StringIO()
        with patch("builtins.input", side_effect=usernames) as fake_input, \
                patch("getpass.getpass", side_effect=passwords), \
                redirect_stdout(out):
            user = login(self.access_control, self.path, clock)
        return user, out.getvalue(), fake_input

    # 1
    def test_valid_login(self):
        user, output, _ = self.simulate_login([USERNAME], [PASSWORD])

        self.assertIsNotNone(user)
        self.assertEqual(user.get_username(), USERNAME)
        self.assertEqual(user.get_user_type(), USER_TYPE)
        self.assertNotIn("access denied", output)
        self.assertNotIn(PASSWORD, output)

    # 2
    def test_wrong_password(self):
        wrong_passwords = [WRONG_PASSWORD, PASSWORD.lower(), PASSWORD + " ", ""]

        for password in wrong_passwords:
            with self.subTest(password=password):
                user, output, _ = self.simulate_login([USERNAME, USERNAME, USERNAME],
                                                      [password, password, password])
                self.assertIsNone(user)
                self.assertIn("access denied", output)

    # 3
    def test_unknown_username(self):
        wrong_usernames = ["NoSuchUser", USERNAME.lower(), "", "Celina"]

        for username in wrong_usernames:
            with self.subTest(username=username):
                # correct password, but for a username that isn't enrolled
                user, output, _ = self.simulate_login([username] * MAX_ATTEMPTS,
                                                      [PASSWORD] * MAX_ATTEMPTS)
                self.assertIsNone(user)
                self.assertIn("access denied", output)

    # 4
    def test_three_login_fails_limit(self):
        self.assertEqual(MAX_ATTEMPTS, 3)

        # 3 wrong attempts: login stops, even though a 4th correct attempt is waiting
        user, output, fake_input = self.simulate_login([USERNAME] * 4,
                                                       [WRONG_PASSWORD] * 3 + [PASSWORD])
        self.assertIsNone(user)
        self.assertEqual(fake_input.call_count, 3)
        self.assertEqual(output.count("access denied"), 3)
        self.assertIn("too many failed attempts", output)

        # 2 wrong attempts then the correct one: still allowed in
        user, output, fake_input = self.simulate_login([USERNAME] * 3,
                                                       [WRONG_PASSWORD, WRONG_PASSWORD, PASSWORD])
        self.assertIsNotNone(user)
        self.assertEqual(fake_input.call_count, 3)

    # 5
    def test_teller_business_hours(self):
        add_record(TELLER_USERNAME, TELLER_PASSWORD, UserType.TELLER, self.path)

        inside_hours = [(9, 0), (12, 0), (16, 59), (17, 0)]
        outside_hours = [(0, 0), (8, 59), (17, 1), (23, 59)]

        for hour, minute in inside_hours:
            with self.subTest(time=f"{hour:02d}:{minute:02d}", expected="allowed"):
                user, _, _ = self.simulate_login([TELLER_USERNAME], [TELLER_PASSWORD],
                                                 fixed_clock(hour, minute))
                self.assertIsNotNone(user)
                self.assertEqual(user.get_user_type(), UserType.TELLER)

        for hour, minute in outside_hours:
            with self.subTest(time=f"{hour:02d}:{minute:02d}", expected="denied"):
                user, output, _ = self.simulate_login([TELLER_USERNAME], [TELLER_PASSWORD],
                                                      fixed_clock(hour, minute))
                self.assertIsNone(user)
                self.assertIn("access denied", output)
                self.assertIn("Business hours", output)

    # 6
    def test_non_teller_outside_business_hours(self):
        outside_hours = [(0, 0), (8, 59), (17, 1), (23, 59)]

        for user_type in UserType:
            if user_type == UserType.TELLER:
                continue
            username = f"User{user_type.get_id()}"
            add_record(username, PASSWORD, user_type, self.path)

            for hour, minute in outside_hours:
                with self.subTest(user_type=user_type.name, time=f"{hour:02d}:{minute:02d}"):
                    user, _, _ = self.simulate_login([username], [PASSWORD], fixed_clock(hour, minute))
                    self.assertIsNotNone(user)
                    self.assertEqual(user.get_user_type(), user_type)

    # 7
    def test_user_type_only_sees_permitted_operations(self):
        for user_type, expected in EXPECTED_OPERATIONS.items():
            with self.subTest(user_type=user_type.name):
                username = f"User{user_type.get_id()}"
                add_record(username, PASSWORD, user_type, self.path)
                user, _, _ = self.simulate_login([username], [PASSWORD])

                out = io.StringIO()
                with redirect_stdout(out):
                    operations = available_operations(user, self.access_control, NOON)
                output = out.getvalue()

                self.assertEqual(set(operations), expected)
                for op in Operation:
                    line = f"{op.get_id()}, {op.get_name()}"
                    if op in expected:
                        self.assertIn(line, output)
                    else:
                        self.assertNotIn(line, output)   # not permitted -> not shown

    # 8
    def test_invalid_choice_asks_again(self):
        add_record("ClientUser", PASSWORD, UserType.CLIENT, self.path)
        client_user, _, _ = self.simulate_login(["ClientUser"], [PASSWORD])

        # "3" (modify portfolio) exists, but a Client is not allowed to do it
        invalid_choices = [str(OP.MODIFY_INVESTMENT_PORTFOLIO.get_id()), "99", "0", "-1", "abc", "1.5"]
        valid_choice = str(OP.VIEW_ACCOUNT_BALANCE.get_id())

        out = io.StringIO()
        with patch("builtins.input", side_effect=invalid_choices + [valid_choice, ""]) as fake_input, \
                redirect_stdout(out):
            session(client_user, self.access_control, NOON)
        output = out.getvalue()

        # asked again after each invalid choice, then the valid choice, then Enter to log out
        self.assertEqual(fake_input.call_count, len(invalid_choices) + 2)
        self.assertEqual(output.count("invalid choice"), len(invalid_choices))
        self.assertIn(f"operation {valid_choice} ({OP.VIEW_ACCOUNT_BALANCE.get_name()}) selected", output)
        self.assertNotIn(f"({OP.MODIFY_INVESTMENT_PORTFOLIO.get_name()}) selected", output)
        self.assertIn("logged out", output)


if __name__ == "__main__":
    unittest.main()
