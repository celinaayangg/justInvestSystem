"""
Celina Yang - 101299938

Problem 3a

Enrollment for users where there is a command line interface that asks the user for a username, usertype, and a password.
The password is checked by the proactive password checker before signup is successful and the user is added on file.
"""

import getpass

from src.Problem1c import UserType
from src.Problem2c import add_record, PASSWORD_FILE

from src.Problem3b import password_checker

# enrol a new user
def enrol_new_user(username: str, password: str, user_type: UserType, path: str = PASSWORD_FILE):

    # checking that the password is allowed
    proactive_password_check = password_checker(username, password)

    if proactive_password_check:
        return proactive_password_check

    # attempting to enrol user provided the username
    try:
        add_record(username, password, user_type, path)
    except ValueError as e:
        return str(e)

    return None

# return readable user type
def user_type_string(user_type: UserType):
    return user_type.get_name().replace("_", " ").title()


# choose the type of user
def choose_user_type():

    options = {user.get_id(): user for user in UserType}
    print("Choose user type\n")

    for option_id, user in options.items():
        print(f"{option_id}. {user_type_string(user)}")

    # will continue asking until valid choice is entered
    while True:
        choice = input("Enter choice of type of user: ").strip()
        if choice.isdigit() and int(choice) in options:
            return options[int(choice)]
        print("invalid choice. try again")

# sign up the new user
def signup_user(path: str = PASSWORD_FILE):
    print("SystemSignup\n")

    # ask for username, user type, and password
    username = input("Enter username: ").strip()
    user_type = choose_user_type()
    password = getpass.getpass("Enter password: ")
    confirm_password = getpass.getpass("Re-enter password")

    # check if reentered password matches
    if password != confirm_password:
        print("failed signup, passwords do not match")
        return False

    errors = enrol_new_user(username, password, user_type, path)

    # if signup fails due to error
    if errors:
        print("signup failed")
        print(f" - {errors}")
        return False

    print("successful enrolment")
    return True

# run signup
def main():
    print("justInvest System\n")

    # allows users to attempt to signup after failed attempts
    while not signup_user():
        again = input("sign up again? (Y / N): ").strip().upper()
        if again != "Y":
            break
        print()

if __name__ == "__main__":
    main()