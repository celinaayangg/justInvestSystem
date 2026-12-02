from enum import Enum
from datetime import datetime, time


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



# using Operation class
OP = Operation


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







class UserType(Enum):

    CLIENT = (1, [Role.CLIENT])
    PREMIUM_CLIENT = (2, [Role.CLIENT, Role.PREMIUM_CLIENT])
    EMPLOYEE = (3, [Role.EMPLOYEE])
    FINANCIAL_ADVISOR = (4, [Role.EMPLOYEE, Role.FINANCIAL_ADVISOR])
    FINANCIAL_PLANNER = (5, [Role.EMPLOYEE, Role.FINANCIAL_PLANNER])
    TELLER = (6, [Role.EMPLOYEE, Role.TELLER])

    def get_id(self):
        return self.value[0]

    def get_name(self):
        return self.name

    def get_roles(self):
        return self.value[1]

    def has_role(self, role):
        return role in self.get_roles()






class User:

    def __init__(self, username, type_of_user):
        self._username = username
        self._type_of_user = type_of_user

    def get_username(self):
        return self._username

    def get_user_type(self):
        return self._type_of_user

    def get_roles(self):
        return self.get_user_type().get_roles()








BUSINESS_START = time(9,00)
BUSINESS_END = time(17,00)

RESTRICTED_ROLES = frozenset({Role.TELLER})

class AccessControl:

    def __init__(self, business_start = BUSINESS_START, business_end = BUSINESS_END, restricted_roles = RESTRICTED_ROLES):
        self._business_start = business_start
        self._business_end = business_end
        self._restricted_roles = restricted_roles


    ## set of operations the users roles permits (without time constraints)
    def get_user_permissions(self, user):
        authorized_operations = set()
        for role in user.get_roles():
            for operation in role.get_authorized_operations():
                authorized_operations.add(operation)

        return authorized_operations


    ## checking current time if it matches with business hours
    def within_business_hours(self, current_time):
        return self._business_start <= current_time <= self._business_end


    ## checking if the user has access during the current time
    def check_business_hours_access(self, user, current_time = None):
        if current_time is None:
            current_time = datetime.now().time()

        check_restricted_roles = any(role in self._restricted_roles for role in user.get_roles())

        if check_restricted_roles:
            return self.within_business_hours(current_time)
        return True

    ## checkinf if the user can use the system
    def has_system_access(self, user, current_time = None):
        if user is None:
            return False

        return self.check_business_hours_access(user, current_time)


    ## show operations
    def get_accessible_operations(self, user, current_time = None):
        if not self.has_system_access(user, current_time):
            return []
        return self.get_user_permissions(user)


    ## checking if the user can perform operations during the current time
    def is_authorized(self, user, operation, current_time):
        if not self.has_system_access(user, current_time):
            return False
        return operation in self.get_user_permissions(user)


