import hashlib
import hmac
import os
import secrets

from dataclasses import dataclass

from Problem1c import UserType

PASSWORD_FILE = "../passwd.txt"
SALT = 16
HASH = 32
NUM_FIELDS = 3
FIELD_SEPARATOR = ":"
HASH_SEPARATOR = "$"
ITERATIONS = 600_000 ## min iterations needed
FILE_MODE = 0o600 ## owner read write only

INVALID_USERNAME_CHARS = (FIELD_SEPARATOR, "\n", "\r", " ", "\t") ## chars not allowed in username

@dataclass(frozen=True)
class PasswdRecord:
    username: str
    user_type: UserType
    password_hash: str

    def to_line(self) -> str:
        return FIELD_SEPARATOR.join([self.username, self.user_type.get_name(),
                               self.password_hash])

    @staticmethod
    def from_line(line: str) -> "PasswdRecord":
        """Parse one line; raises ValueError/KeyError if malformed."""
        parts = line.rstrip("\r\n").split(FIELD_SEPARATOR)
        if len(parts) != NUM_FIELDS:
            raise ValueError("malformed record")
        username, type_name, password_hash = parts
        return PasswdRecord(username, UserType[type_name], password_hash)


def hash_password(password: str):
    salt = secrets.token_bytes(SALT)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS, dklen=HASH)

    return HASH_SEPARATOR.join(["pbkdf2_sha256", str(ITERATIONS), salt.hex(), digest.hex()])



def read_hash(hash_string: str) -> tuple[str, int, bytes, bytes]:
    try:
        algorithm, iteration_str, salt_hex, digest_hex = \
            hash_string.split(HASH_SEPARATOR)

        return (algorithm, int(iteration_str), bytes.fromhex(salt_hex), bytes.fromhex(digest_hex))

    except ValueError:
        raise Exception ("read hash error")


def verify_password(password: str, stored_hash: str):
    algorithm, iterations, salt, stored_digest = read_hash(stored_hash)
    if algorithm != "pbkdf2_sha256":
        raise Exception("wrong algorithm")
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations, dklen=len(stored_digest))

    return hmac.compare_digest(candidate, stored_digest)


## return record for username
def retrieve_record(username: str, path: str = PASSWORD_FILE):
    if not os.path.exists(path):
        return None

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


def add_record(username: str, password: str, user_type: UserType, path: str = PASSWORD_FILE):
    if not username or any(c in username for c in INVALID_USERNAME_CHARS):
        raise ValueError("invalid username")
    if not isinstance(user_type, UserType):
        raise ValueError("invalid user type")
    if retrieve_record(username, path) is not None:
        raise ValueError("username already exists")

    record = PasswdRecord(username, user_type, hash_password(password))

    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, FILE_MODE)
    with os.fdopen(fd, "a", encoding="utf-8") as f:
        f.write(record.to_line() + "\n")


