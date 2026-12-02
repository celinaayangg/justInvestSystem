from datetime import datetime

from Problem1c import AccessControl, User, Operation


def system_clock():
    return datetime.now().time()


def available_operations(user: User, access_control: AccessControl, clock = system_clock):
    # sorting operations based on id
    operations = sorted(access_control.get_accessible_operations(user, clock()), key=lambda op: op.get_id())


    user_roles = []
    for role in user.get_roles():
        name = role.get_name().replace("_", " ").title()
        user_roles.append(name)

    user_roles = ";".join(user_roles)

    print(f"username: {user.get_username()}\nuser type: {user.get_user_type()}\n roles: {user_roles(user)}\n")

    if not operations:
        print("no operations available")
        return operations

    print("available operations\n")
    for operation in operations:
        print(f"{operation.get_id()}, {operation.get_name()}")

    return operations

def session(user: User, access_control: AccessControl, clock = system_clock):
    while True:
        operations = available_operations(user, access_control, clock)

        if not operations:
            return

        choice = input("\nwhich operation to perform: ").strip()
        if not choice:
            return
        if not (choice.isdigit() and int(choice) in operations):
            print("invalid")
            return
        operation = operations[int(choice)]
        if not access_control.is_authorized(user, operation, clock):
            print("un authorized")
            return

        print(f"operation {operation.get_id()} ({operation.get_name()} selected")
