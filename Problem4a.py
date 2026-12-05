"""
Celina Yang - 101299938

Problem 4a

User login that checks the inputted username and password with the password file (passwd.txt) then
considers the access control policies. User has maximum login attempts of 3.
"""

import getpass

from datetime import datetime
from Problem1c import User, AccessControl
from Problem2c import PASSWORD_FILE, retrieve_record, verify_password
from Problem4b import session

MAX_ATTEMPTS = 3

# current local time
def system_clock():
    return datetime.now().time()

# check username and password with password file
def authenticate(username: str, password: str, path: str = PASSWORD_FILE):
    record = retrieve_record(username, path)

    # if the record does not exist
    if record is None:
        return None

    # verify the password
    try:
        if not verify_password(password, record.password_hash):
            return None
    except Exception:
        return None

    return User(record.username, record.user_type)

# display access denied if the login fails
def deny_access():
    print("access denied")

# prompt system login through asking for credentials and attempt to login
def login(access_control: AccessControl, path: str = PASSWORD_FILE, clock = system_clock):

    for attempt in range (1, MAX_ATTEMPTS + 1):
        username = input("Enter username: ").strip()
        password = getpass.getpass("Enter password: ") # hides the password in python

        user = authenticate(username, password, path)
        if user is None:
            deny_access()
            continue

        # checking access control
        if not access_control.has_system_access(user, clock()):
            deny_access()
            print("Business hours: 9:00 - 17:00")
            return None

        return user

    print ("too many failed attempts")
    return None

# run the login system
def main() -> None:
    access_control = AccessControl()
    print("justInvest System\n")

    user = login(access_control)
    if user is None:
        return

    print("access successful")
    session(user,access_control)

if __name__ == "__main__":
    main()