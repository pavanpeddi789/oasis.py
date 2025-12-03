# save as pwgen_cli.py
import secrets
import string

def generate_password(length=12, use_lower=True, use_upper=True, use_digits=True, use_symbols=True):
    alphabet = ''
    if use_lower:  alphabet += string.ascii_lowercase
    if use_upper:  alphabet += string.ascii_uppercase
    if use_digits: alphabet += string.digits
    if use_symbols: alphabet += '!@#$%^&*()-_=+[]{};:,.<>?/~`'  # adjust allowed symbols if needed

    if not alphabet:
        raise ValueError("At least one character type must be selected.")

    # ensure password contains at least one of each selected category
    pwd = []
    if use_lower:  pwd.append(secrets.choice(string.ascii_lowercase))
    if use_upper:  pwd.append(secrets.choice(string.ascii_uppercase))
    if use_digits: pwd.append(secrets.choice(string.digits))
    if use_symbols: pwd.append(secrets.choice('!@#$%^&*()-_=+[]{};:,.<>?/~`'))

    # fill remaining with secure random choices
    while len(pwd) < length:
        pwd.append(secrets.choice(alphabet))

    # shuffle securely
    secrets.SystemRandom().shuffle(pwd)
    return ''.join(pwd)

if __name__ == "__main__":
    try:
        length = int(input("Password length (e.g. 12): ") or 12)
    except ValueError:
        length = 12

    # simple prompts, default to True for each
    use_lower  = input("Include lowercase? [Y/n]: ").strip().lower() != 'n'
    use_upper  = input("Include uppercase? [Y/n]: ").strip().lower() != 'n'
    use_digits = input("Include digits? [Y/n]: ").strip().lower() != 'n'
    use_symbols= input("Include symbols? [Y/n]: ").strip().lower() != 'n'

    try:
        pwd = generate_password(length, use_lower, use_upper, use_digits, use_symbols)
        print("\nGenerated password:\n" + pwd)
    except ValueError as e:
        print("Error:", e)
