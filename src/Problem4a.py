import getpass
from datetime import datetime

from Problem1c import User, AccessControl
from Problem2c import PASSWORD_FILE, retrieve_record, verify_password

MAX_ATTEMPTS = 3

## current local time
def system_clock():
    return datetime.now().time()


def authenticate(username: str, password: str, path: str = PASSWORD_FILE):
    record = retrieve_record(username, path)
    if record is None:
        return None

    try:
        if not verify_password(password, record.password_hash):
            return None
    except Exception:
        return None

    return User(record.username, record.user_type)

def deny_access():
    print("access denied")



def login(access_control: AccessControl, path: str = PASSWORD_FILE, clock = system_clock):

    for attempt in range (1, MAX_ATTEMPTS + 1):
        username = input("Enter username: ").strip()
        password = getpass.getpass("Enter password: ")

        user = authenticate(username, password, path)
        if user is None:
            deny_access()
            continue


        if not access_control.has_system_access(user, clock()):
            deny_access()
            print("Business hours: 9:00 - 17:00")
            return None

        return user

    print ("too many failed attempts")
    return None


def main() -> None:
    access_control = AccessControl()
    print("justInvest System\n")

    user = login(access_control)
    if user is None:
        return

    print("access successful")


if __name__ == "__main__":
    main()