from datetime import datetime
from pydoc import describe

from Problem1c import AccessControl, User, Operation


def system_clock():
    return datetime.now().time()


def available_operations(user: User, access_control: AccessControl, current_time = system_clock()):
    operations = access_control.get_accessible_operations(user, current_time)
    for op in Operation:
        print(f"available operations\n{op.get_id()} -- {op.get_name()}")


def session(user: User, access_control: AccessControl, clock = system_clock()):
    available_operations(user, access_control, clock)
    operations = {op.get_id(): op for op in Operation}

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

    print(f"operation {operation.get_id()} selected")
