from enum import Enum
from operation import Operation as OP

class Role(Enum):

    CLIENT = (1, [OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO, OP.VIEW_FINANCIAL_ADVISOR_CONTACT_INFO])
    PREMIUM_CLIENT = (2, [OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_FINANCIAL_PLANNER_CONTACT_INFO])
    EMPLOYEE = (3, [OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO])
    FINANCIAL_ADVISOR = (4, [OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_PRIVATE_CONSUMER_INSTRUMENTS])
    FINANCIAL_PLANNER = (5, [OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_MONEY_MARKET_INSTRUMENTS, OP.VIEW_PRIVATE_CONSUMER_INSTRUMENTS])
    TELLER = (6, [])

    def get_name(self):
        return self.name

    def get_authorized_operations(self):
        return self.value[1]

    def is_authorized_for_operation(self, operation):
        return operation in self.get_authorized_operations()
