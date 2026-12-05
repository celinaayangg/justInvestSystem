import unittest
from datetime import time

from src.Problem1c import AccessControl, Operation, Role, User, UserType

CLIENT = User("SashaKim", UserType.CLIENT)
PREMIUM_CLIENT = User("NoorAbbasi", UserType.PREMIUM_CLIENT)
EMPLOYEE = User("CelinaYang", UserType.EMPLOYEE)
FINANCIAL_ADVISOR = User("MikaelChen", UserType.FINANCIAL_ADVISOR)
FINANCIAL_PLANNER = User("EllisNakamura", UserType.FINANCIAL_PLANNER)
TELLER = User("AlexHayes", UserType.TELLER)
ALL_USERS = [CLIENT, PREMIUM_CLIENT, FINANCIAL_ADVISOR, FINANCIAL_PLANNER, TELLER]
EMPLOYEES = [FINANCIAL_ADVISOR, FINANCIAL_PLANNER, TELLER]

START = time(9, 00)
END = time(17, 00)

BEFORE_START = time(8, 59,59)
AFTER_END = time(17, 00, 0o1)

AFTER_START = time(9,00,0o1)
BEFORE_END = time(16,59,59)

MID_BUSINESS = time(13,00,00)
MID_OUTSIDE_BUSINESS = time(22,00,00)


class TestAccessControl(unittest.TestCase):

    def setUp(self):
        self.ac = AccessControl()

    def allowed_users_assert(self, operation, allowed_users):
        for user in ALL_USERS:
            with self.subTest(user=user.get_user_type().name, operation=operation.name):
                self.assertEqual(self.ac.is_authorized(user, operation, MID_BUSINESS),
                                 user in allowed_users)

    # test inheritance: premium client has both client and premium client operations
    def test_premium_client_inherits_client(self):
        client_operations = set(Role.CLIENT.get_authorized_operations())
        premium_operations = self.ac.get_user_permissions(PREMIUM_CLIENT)

        self.assertTrue(PREMIUM_CLIENT.get_user_type().has_role(Role.CLIENT))
        self.assertTrue(client_operations.issubset(premium_operations))

    # test inheritance: advisor, planner, teller has employee operations and their own role operations
    def test_advisor_planner_teller_inherits_employee(self):
        employee_operations = set(Role.EMPLOYEE.get_authorized_operations())
        for user in EMPLOYEES:
            with self.subTest(user=user.get_user_type().name):
                self.assertTrue(user.get_user_type().has_role(Role.EMPLOYEE))
                self.assertTrue(employee_operations.issubset(self.ac.get_user_permissions(user)))

    # test time teller role time restriction
    def test_teller_restricted_time(self):
        cases = [
            (BEFORE_START, False),
            (START, True),
            (AFTER_START, True),
            (MID_BUSINESS, True),
            (BEFORE_END, True),
            (END, True),
            (AFTER_END, False),
            (MID_OUTSIDE_BUSINESS, False)
        ]

        for t, allowed in cases:
            with self.subTest(time=t.isoformat()):
                self.assertEqual(self.ac.has_system_access(TELLER, t), allowed)
                self.assertEqual(self.ac.is_authorized(TELLER, Operation.VIEW_ACCOUNT_BALANCE, t), allowed)
                self.assertEqual(self.ac.is_authorized(TELLER, Operation.VIEW_INVESTMENT_PORTFOLIO, t), allowed)

    # test view account
    def test_view_account_roles(self):
        self.allowed_users_assert(Operation.VIEW_ACCOUNT_BALANCE, ALL_USERS)

    # test view investment portfolio
    def test_view_investment_portfolio(self):
        self.allowed_users_assert(Operation.VIEW_INVESTMENT_PORTFOLIO, ALL_USERS)

    # test modify investment portfolio
    def test_modify_investment_portfolio(self):
        self.allowed_users_assert(Operation.MODIFY_INVESTMENT_PORTFOLIO, [PREMIUM_CLIENT, FINANCIAL_ADVISOR, FINANCIAL_PLANNER])

    # test view advisor contact details
    def test_view_advisor_contact_info(self):
        self.allowed_users_assert(Operation.VIEW_FINANCIAL_ADVISOR_CONTACT_INFO, [CLIENT, PREMIUM_CLIENT])

    # test view planner contact details
    def test_view_planner_contact_info(self):
        self.allowed_users_assert(Operation.VIEW_FINANCIAL_PLANNER_CONTACT_INFO, [PREMIUM_CLIENT])

    # tset view money market instruments
    def test_view_money_market_instruments(self):
        self.allowed_users_assert(Operation.VIEW_MONEY_MARKET_INSTRUMENTS, [FINANCIAL_PLANNER])

    # test view private consumer instruments
    def test_view_private_consumer_instruments(self):
        self.allowed_users_assert(Operation.VIEW_PRIVATE_CONSUMER_INSTRUMENTS, [FINANCIAL_ADVISOR, FINANCIAL_PLANNER])

    # test outside business hours
    def test_outside_business_hours(self):
        for user in [CLIENT, PREMIUM_CLIENT, FINANCIAL_ADVISOR, FINANCIAL_PLANNER]:
            for t in (BEFORE_START, AFTER_END, MID_OUTSIDE_BUSINESS):
                with self.subTest(user=user.get_user_type().name, time=t.isoformat()):
                    self.assertTrue(self.ac.has_system_access(user, t))
                    self.assertEqual(set(self.ac.get_accessible_operations(user, t)),
                                     self.ac.get_user_permissions(user))

if __name__ == "__main__":
    unittest.main()
