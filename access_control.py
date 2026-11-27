from role import Role
from datetime import datetime, time

BUSINESS_START = time(9,00)
BUSINESS_END = time(17,00)

RESTRICTED_ROLE = Role.TELLER

def get_user_permissions(user):
    authorized_operations = set()
    for role in user.get_roles():
        for operation in role.get_authorized_operations():
            authorized_operations.add(operation)

    return authorized_operations


## checking current time if it matches with business hours
def within_business_hours(current_time):
    if BUSINESS_START >= current_time and BUSINESS_END <= current_time
        return True
    return False

## checking if the user has access during the current time
def check_business_hours_access(user, current_time):

    check_restricted_roles = any(role in RESTRICTED_ROLE for role in user.get_roles())

    if check_restricted_roles:
        return within_business_hours(current_time)
    return True

## checkinf if the user can use the system
def has_system_access(user, current_time):
    if user is None:
        return False

    return check_business_hours_access(user, current_time)

## checking if the user can perform operations during the current time
def is_authorized(user, operation, current_time):
    if not has_system_access(user, current_time):
        return False
    return operation in get_user_permissions(user)

