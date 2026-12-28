import secrets
import string
MIN_LENGTH = 8
MAX_LENGTH = 16
DEFAULT_LENGTH = 20
MAX_SCORE = 7
SYMBOLS = "!-@*%#"

SECURITY_TIPS =[
    "Use at least 12 characters .Longer is stronger.",
    "Never resue on two sites. Each password should be unique.",
    "Use a passord managern so you dont have to remember them all.",
    "Turn on two-factor authentication (2FA) whenever possible.",
    "never share your passwords with anyone. Not even friends or family.",
    "avoid names, birthdays, or common words. Use a random combination of letters, numbers, and symbols.",
    "Change your passwords regularly, especially for sensitive accounts.",
]
def get_character_groups(use_lower, use_upper, use_numbers, use_symbols):
    groups = []
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_numbers:
        groups.append(string.digits)
    if use_symbols:
        groups.append(SYMBOLS)
    return groups

def generate_password(LENGTH=DEFAULT_LENGTH, use_lower=True, use_upper=True, use_numbers=True, use_symbols=True):
    groups = get_character_groups(use_lower, use_upper, use_numbers, use_symbols)
    pool = "".join(groups)

    password_chars = []

    # 1. One character from every chosen group
    for group in groups:
        password_chars.append(secrets.choice(group))

    # 2. Fill the rest up to the length
    while len(password_chars) < LENGTH:
        password_chars.append(secrets.choice(pool))

    # 3. Shuffle the order
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)