from enum import Enum
from role import Role

class UserType(Enum):

    CLIENT = (1, [Role.CLIENT])
    PREMIUM_CLIENT = (2, [Role.CLIENT, Role.PREMIUM_CLIENT])
    FINANCIAL_ADVISOR = (3, [Role.EMPLOYEE, Role.FINANCIAL_ADVISOR])
    FINANCIAL_PLANNER = (4, [Role.EMPLOYEE, Role.FINANCIAL_PLANNER])
    TELLER = (5, [Role.EMPLOYEE, Role.TELLER])

    def get_id(self):
        return self.value[0]

    def get_name(self):
        return self.name

    def get_roles(self):
        return self.value[1]

    def has_role(self, role):
        return role in self.get_roles()