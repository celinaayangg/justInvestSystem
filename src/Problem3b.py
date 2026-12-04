import string

"""
Celina Yang - 101299938

Problem 3b

Proactive password checker. Checks user password against the password policy and common and weak passwords file.
"""

MIN_LENGTH = 8
MAX_LENGTH = 12
ALLOWED_SPECIAL_CHARACTERS = "!@#$%*&"
COMMON_PASSWORDS_FILE = "../common_weak_passwords.txt"

# loading the list of common and weak passwords
def load_common_passwords_file(path: str):

    # check each line of the file
    with open(path, "r", encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}

# check if the password is in the common and weak passwords file
def check_common_password(password: str, path: str):

    return password in load_common_passwords_file(path) # true if password is in the file otherwise false

# check if the password fits the password policy criteria
def password_checker(username: str, password: str, common_passwords_file: str = COMMON_PASSWORDS_FILE):

    if username is None:
        username = ""
    u = username.strip()

    # empty password
    if password is None:
        return "password cannot be empty"

    # length of password
    if len(password) < MIN_LENGTH or len(password) > MAX_LENGTH:
        return f"password must be between {MIN_LENGTH} and {MAX_LENGTH}"

    # username and password match
    if password.lower() == u.lower():
        return "password must not be same as username"

    has_uppercase = any(c in string.ascii_uppercase for c in password) # lowercase
    has_lowercase = any(c in string.ascii_lowercase for c in password) # uppercase
    has_digit = any(c in string.digits for c in password) # digit
    has_special_character = any(c in ALLOWED_SPECIAL_CHARACTERS for c in password) # special character

    if not has_uppercase:
        return "password needs uppercase"

    if not has_lowercase:
        return "password needs lowercase"

    if not has_digit:
        return "password needs a digit"

    if not has_special_character:
        return "password needs a valid special character"

    # check common and weak password file
    try:
        verify_common = check_common_password(password, common_passwords_file)

    except OSError:
        return "common passwords file cannot be read"

    if verify_common:
        return "password is too common or weak"

    return None