"""
Celina Yang - 101299938

Problem 4b

After successful login, display system information including username, user type, and list of permitted operations.
User can select an operation or click enter to logout.
"""

from datetime import datetime
from Problem1c import AccessControl, User, Operation

# current local time
def system_clock():
    return datetime.now().time()

# displays the user details and the permitted operations that can be performed at current time
def available_operations(user: User, access_control: AccessControl, clock = system_clock):

    # sorting operations based on id
    operations = sorted(access_control.get_accessible_operations(user, clock()), key=lambda op: op.get_id())

    user_roles = []
    for role in user.get_roles():
        name = role.get_name().replace("_", " ").title()
        user_roles.append(name)

    print(f"\nUsername: {user.get_username()}")
    print(f"User type: {user.get_user_type().get_name().replace('_', ' ').title()}")
    print("Roles: " + ", ".join(r.get_name().replace('_', ' ').title() for r in user.get_roles()))

    if not operations:
        print("no operations available")
        return operations

    print("available operations\n")
    for operation in operations:
        print(f"{operation.get_id()}, {operation.get_name()}")

    return operations

# run until user logs out or loses access
def session(user: User, access_control: AccessControl, clock = system_clock):

    while True:
        operations = available_operations(user, access_control, clock) # menu each time

        if not operations:
            return

        choice = input("\nwhich operation to perform (click 'enter' to log out): ").strip()

        if not choice:
            print("logged out")
            return

        menu = {op.get_id(): op for op in operations}

        if not (choice.isdigit() and int(choice) in menu):
            print("invalid choice")
            continue
        operation = menu[int(choice)]

        if not access_control.is_authorized(user, operation, clock()):
            print("unauthorized")
            continue

        print(f"operation {operation.get_id()} ({operation.get_name()}) selected")
