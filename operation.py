from enum import Enum

class Operation(Enum):

    VIEW_ACCOUNT_BALANCE = (1, "view account balance")
    VIEW_INVESTMENT_PORTFOLIO = (2, "view investment portfolio")
    MODIFY_INVESTMENT_PORTFOLIO = (3, "modify investment portfolio")
    VIEW_FINANCIAL_ADVISOR_CONTACT_INFO = (4, "view contact details of financial advisor")
    VIEW_FINANCIAL_PLANNER_CONTACT_INFO = (5, "view contact details of financial planner")
    VIEW_MONEY_MARKET_INSTRUMENTS = (6, "view money market instruments")
    VIEW_PRIVATE_CONSUMER_INSTRUMENTS = (7, "view private consumer instruments")

    # get operation id
    def get_id(self):
        return self.value[0]

    # get operation description
    def get_name(self):
        return self.value[1]

