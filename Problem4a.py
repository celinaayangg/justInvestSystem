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
    print("access deined")



def login(access_control: AccessControl, path: str = PASSWORD_FILE, clock = system_clock()):
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    user = authenticate(username, password, path)
    if user is None:
        deny_access()
        return None


    if not access_control.has_system_access(user, clock):
        deny_access()
        print("Business hours: 9:00 - 5:00")
        return None

    return user


def main() -> None:
    access_control = AccessControl()
    print("justInvest System\n")
    print("Operations\n"
          "1."
          "2."
          "3."
          "4."
          "\n")

    user = login(access_control)
    if user is None:
        return


if __name__ == "__main__":
    main()