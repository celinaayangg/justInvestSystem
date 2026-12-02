import getpass

from Problem1c import UserType
from Problem2c import add_record, PASSWORD_FILE

from Problem3b import password_checker

## enrolling a new user
def enrol_new_user(username: str, password: str, user_type: UserType, path: str = PASSWORD_FILE):

    # checking that the password is allowed
    proactive_password_check = password_checker(username, password)

    if proactive_password_check:
        return proactive_password_check

    # attempting to enrol user provided the username
    try:
        add_record(username, password, user_type, path)
    except ValueError:
        print(f"{username} invalid username or already exists")

## replacing the userType to make more presentable when displayed
def user_type_string(user_type: UserType):
    return user_type.get_name().replace("_", " ").title()


## choosing the type of user
def choose_user_type():
    options = {user.get_id(): user for user in UserType}
    print("Choose user type\n")
    for option_id, user in options.items():
        print(f"{option_id}. {user_type_string(user)}")

    while True:
        choice = input("Enter choice of type of user: ").strip()
        if choice.isdigit() and int(choice) in options:
            return options[int(choice)]
        print("invald choice. trry again")

## signing up the new user
def signup_user(path: str = PASSWORD_FILE):
    print("SystemSignup\n")

    username = input("Enter username: ").strip()
    user_type = choose_user_type()
    password = getpass.getpass("Enter password: ")
    confirm_password = getpass.getpass("Re-enter password")

    if password != confirm_password:
        print("failed signup, passwords do not match")
        return False

    errors = enrol_new_user(username, password, user_type, path)

    # if signup fails due to error
    if errors:
        print("signup failed")
        print(f" - {errors}")
        return False

    print("successful enrollemtn")
    return True




def main():
    print("justInvest System\n")
    while not signup_user():
        again = input("sign up again? (Y / N): ").strip().upper()
        if again != "Y":
            break
        print()




if __name__ == "__main__":
    main()