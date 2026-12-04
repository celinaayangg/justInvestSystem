import string

MIN_LENGTH = 8
MAX_LENGTH = 12
ALLOWED_SPECIAL_CHARACTERS = "!@#$%*&"
COMMON_PASSWORDS_FILE = "../common_passwords.txt"


def load_common_passwords_file(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def check_common_password(password: str, path: str):
    return password in load_common_passwords_file(path)

def password_checker(username: str, password: str, common_passwords_file: str = COMMON_PASSWORDS_FILE):
    if username is None:
        username = ""
    u = username.strip()

    if password is None:
        return "password cannot be empty"

    if len(password) < MIN_LENGTH or len(password) > MAX_LENGTH:
        return (f"password must be between {MIN_LENGTH} and {MAX_LENGTH}")

    if password.lower() == u.lower():
        return "password must not be same as username"

    has_uppercase = any(c in string.ascii_uppercase for c in password)
    has_lowercase = any(c in string.ascii_lowercase for c in password)
    has_digit = any(c in string.digits for c in password)
    has_special_character = any(c in ALLOWED_SPECIAL_CHARACTERS for c in password)

    if not has_uppercase:
        return "password needs uppercase"

    if not has_lowercase:
        return "password needs lowercase"

    if not has_digit:
        return "password needs a digit"

    if not has_special_character:
        return "password needs a valid special character"


    try:
        verify_common = check_common_password(password, common_passwords_file)

    except OSError:
        return "common passwords file cannot be read"


    if verify_common:
        return "password is too common / weak"

    return None