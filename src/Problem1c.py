from enum import Enum
from datetime import datetime, time

"""
Celina Yang - 101299938

Problem 1c

Implement RBAC model for the system.

Users have a UserType and each UserType consists of one or more Roles and and Roles provide permitted operations.
Users with the Teller role have restricted system access based on business hours.
"""

class Operation(Enum):
    """
    Operation a user can perform.
    Each operation value consists of (operation ID, description).
    """
    VIEW_ACCOUNT_BALANCE = (1, "view account balance")
    VIEW_INVESTMENT_PORTFOLIO = (2, "view investment portfolio")
    MODIFY_INVESTMENT_PORTFOLIO = (3, "modify investment portfolio")
    VIEW_FINANCIAL_ADVISOR_CONTACT_INFO = (4, "view contact details of financial advisor")
    VIEW_FINANCIAL_PLANNER_CONTACT_INFO = (5, "view contact details of financial planner")
    VIEW_MONEY_MARKET_INSTRUMENTS = (6, "view money market instruments")
    VIEW_PRIVATE_CONSUMER_INSTRUMENTS = (7, "view private consumer instruments")

    # get operation ID
    def get_id(self):
        return self.value[0]

    # get operation description
    def get_name(self):
        return self.value[1]

# using Operation class
OP = Operation


class Role(Enum):
    """
    A role and the operation the role permits.
    Each role value consists of (role ID, list of authorized operations).
    """

    CLIENT = (1, [OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO, OP.VIEW_FINANCIAL_ADVISOR_CONTACT_INFO])
    PREMIUM_CLIENT = (2, [OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_FINANCIAL_PLANNER_CONTACT_INFO])
    EMPLOYEE = (3, [OP.VIEW_ACCOUNT_BALANCE, OP.VIEW_INVESTMENT_PORTFOLIO])
    FINANCIAL_ADVISOR = (4, [OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_PRIVATE_CONSUMER_INSTRUMENTS])
    FINANCIAL_PLANNER = (5, [OP.MODIFY_INVESTMENT_PORTFOLIO, OP.VIEW_MONEY_MARKET_INSTRUMENTS, OP.VIEW_PRIVATE_CONSUMER_INSTRUMENTS])
    TELLER = (6, [])

    # get role name
    def get_name(self):
        return self.name

    # get authorized operations the role grants
    def get_authorized_operations(self):
        return self.value[1]

    # checks if the role grants an operation
    def is_authorized_for_operation(self, operation):
        return operation in self.get_authorized_operations()


class UserType(Enum):
    """
    A UserType consists of (user ID, list of roles).
    UserType displays role inheritance where some roles inherit other roles.
    (ie. Premium Client holds Client and Premium Client roles)
    """

    CLIENT = (1, [Role.CLIENT])
    PREMIUM_CLIENT = (2, [Role.CLIENT, Role.PREMIUM_CLIENT])
    EMPLOYEE = (3, [Role.EMPLOYEE])
    FINANCIAL_ADVISOR = (4, [Role.EMPLOYEE, Role.FINANCIAL_ADVISOR])
    FINANCIAL_PLANNER = (5, [Role.EMPLOYEE, Role.FINANCIAL_PLANNER])
    TELLER = (6, [Role.EMPLOYEE, Role.TELLER])

    # get user type ID
    def get_id(self):
        return self.value[0]

    # get user type name
    def get_name(self):
        return self.name

    # get roles of user type
    def get_roles(self):
        return self.value[1]

    # check if the user type has role
    def has_role(self, role):
        return role in self.get_roles()


class User:
    """
    User identified by username and user type.
    """

    # create a user
    def __init__(self, username, type_of_user):
        self._username = username # user's username
        self._type_of_user = type_of_user # user's user type

    # get username
    def get_username(self):
        return self._username

    # get user type
    def get_user_type(self):
        return self._type_of_user

    # get roles the user holds
    def get_roles(self):
        return self.get_user_type().get_roles()


BUSINESS_START = time(9,00) # business hour start time restriction
BUSINESS_END = time(17,00) # business hour end time restriction

RESTRICTED_ROLES = frozenset({Role.TELLER}) # role who has limited access to business hours

class AccessControl:
    """
    Determines which operations a user can perform and when.
    """

    # initialize access control check
    def __init__(self, business_start = BUSINESS_START, business_end = BUSINESS_END, restricted_roles = RESTRICTED_ROLES):
        self._business_start = business_start # start of business hours
        self._business_end = business_end # end of business hours
        self._restricted_roles = restricted_roles # roles restricted to business hours

    # get set of operations the user role permits without time constraints
    def get_user_permissions(self, user):
        authorized_operations = set()
        for role in user.get_roles():
            for operation in role.get_authorized_operations():
                authorized_operations.add(operation)

        return authorized_operations

    # check the current time if it matches with business hours
    def within_business_hours(self, current_time):
        return self._business_start <= current_time <= self._business_end

    # check if the user has access during the current time
    def check_business_hours_access(self, user, current_time = None):
        if current_time is None:
            current_time = datetime.now().time()

        check_restricted_roles = any(role in self._restricted_roles for role in user.get_roles())

        if check_restricted_roles:
            return self.within_business_hours(current_time)
        return True

    # check if the user can use the system
    def has_system_access(self, user, current_time = None):
        if user is None:
            return False

        return self.check_business_hours_access(user, current_time)

    ## get operations the user can perform during the current time
    def get_accessible_operations(self, user, current_time = None):
        if not self.has_system_access(user, current_time):
            return []
        return self.get_user_permissions(user)

    # check if the user can perform operations during the current time
    def is_authorized(self, user, operation, current_time):
        if not self.has_system_access(user, current_time):
            return False
        return operation in self.get_user_permissions(user)


