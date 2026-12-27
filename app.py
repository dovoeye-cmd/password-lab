import secrets
import string
MIN_LENGTH = 8
MAX_LENGTH = 16
DEFAULT_LENGTH = 16
MAX_SCORE = 7
SYMBOLS = "!@#$%^&*()_+-=[]{}|;:,.<>?/`~"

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
    pull="".join(groups)
    password = ""
    for i in range(LENGTH):
        password += secrets.choice(pull)
    return password