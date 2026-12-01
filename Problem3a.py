import getpass

from Problem1c import UserType
from Problem2c import add_record, PASSWORD_FILE


def enrol_new_user(username: str, password: str, user_type: UserType, path: str = PASSWORD_FILE):
    try:
        add_record(username, password, user_type, path)
    except ValueError:
        print(f"{username} invalid username or already exists")

def user_type_string(user_type: UserType):
    return user_type.get_name().replace("-", " ").title()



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


def signup_user(path: str = PASSWORD_FILE):
    print("SystemSignup\n")

    username = input("Enter username: ").strip()
    user_type = choose_user_type()
    password = input("Enter password: ").strip()

    errors = enrol_new_user(username, password, user_type, path)
    if errors:
        print("signup failed")
        for error in errors:
            print(f" - {error}")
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