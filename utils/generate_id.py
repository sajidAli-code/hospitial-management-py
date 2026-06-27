import secrets
import string

ALPHANUMERIC = string.ascii_uppercase + string.digits

def generate_id():
    return "".join(secrets.choice(ALPHANUMERIC) for _ in range(6))