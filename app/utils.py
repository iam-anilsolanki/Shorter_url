import random
import string


def generate_short_code(length: int = 6) -> str:
    """Generate a random alphanumeric short code."""
    charset = string.ascii_letters + string.digits
    return "".join(random.choices(charset, k=length))
