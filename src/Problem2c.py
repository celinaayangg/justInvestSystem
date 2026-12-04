import hashlib
import hmac
import os
import secrets

from dataclasses import dataclass
from Problem1c import UserType

"""
Celina Yang - 101299938

Problem 1c

Implement RBAC model for the system.

Users have a UserType and each UserType consists of one or more Roles and and Roles provide permitted operations.
Users with the Teller role have restricted system access based on business hours.
"""

PASSWORD_FILE = "../passwd.txt"
SALT = 16 # salt length
HASH = 32 # digest length
NUM_FIELDS = 3
FIELD_SEPARATOR = ":"
HASH_SEPARATOR = "$"
ITERATIONS = 600_000 # min iterations needed
FILE_MODE = 0o600 # owner read write only

INVALID_USERNAME_CHARS = (FIELD_SEPARATOR, "\n", "\r", " ", "\t") # characters not allowed in username

@dataclass(frozen=True)
class PasswdRecord:
    """
    One record of the password file that contains the username, user type and the password hash.
    """

    username: str
    user_type: UserType
    password_hash: str

    # converting the record into password file format
    def to_line(self) -> str:
        return FIELD_SEPARATOR.join([self.username, self.user_type.get_name(),
                               self.password_hash])

    # parsing line of password file into a record
    @staticmethod
    def from_line(line: str) -> "PasswdRecord":

        parts = line.rstrip("\r\n").split(FIELD_SEPARATOR)

        if len(parts) != NUM_FIELDS:
            raise ValueError("record has error")
        username, type_name, password_hash = parts

        return PasswdRecord(username, UserType[type_name], password_hash)

# hash a password using PBKDF2-HMAC-SHA256 with a new salt
def hash_password(password: str):
    salt = secrets.token_bytes(SALT) # salt value
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS, dklen=HASH)

    return HASH_SEPARATOR.join(["pbkdf2_sha256", str(ITERATIONS), salt.hex(), digest.hex()])

# split the password hash into parts (algorithm name, iteration count, salt bytes, digest bytes)
def read_hash(hash_string: str) -> tuple[str, int, bytes, bytes]:
    try:
        algorithm, iteration_str, salt_hex, digest_hex = \
            hash_string.split(HASH_SEPARATOR)

        return algorithm, int(iteration_str), bytes.fromhex(salt_hex), bytes.fromhex(digest_hex)

    except ValueError:
        raise Exception ("read hash error")

# verify password to a stored hash
def verify_password(password: str, stored_hash: str):
    algorithm, iterations, salt, stored_digest = read_hash(stored_hash)

    if algorithm != "pbkdf2_sha256":
        raise Exception("wrong algorithm")

    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations, dklen=len(stored_digest))

    return hmac.compare_digest(candidate, stored_digest) # true or false if password matches

# return user record in password file
def retrieve_record(username: str, path: str = PASSWORD_FILE):

    # check if the file path exists
    if not os.path.exists(path):
        return None

    # check each line of the file and stop when username matches
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            try:
                record = PasswdRecord.from_line(line)
            except (ValueError, KeyError):
                continue
            if record.username == username:
                return record
    return None

# hash user password and add the user's record to the file.
def add_record(username: str, password: str, user_type: UserType, path: str = PASSWORD_FILE):
    if not username or any(c in username for c in INVALID_USERNAME_CHARS):
        raise ValueError("invalid username")
    if not isinstance(user_type, UserType):
        raise ValueError("invalid user type")
    if retrieve_record(username, path) is not None:
        raise ValueError("username already exists")

    record = PasswdRecord(username, user_type, hash_password(password))

    # setting file permissions
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, FILE_MODE)
    with os.fdopen(fd, "a", encoding="utf-8") as f:
        f.write(record.to_line() + "\n")


