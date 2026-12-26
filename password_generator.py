import secrets
import string


class PasswordGenerator:
    def generate(
        self,
        length=16,
        uppercase=True,
        lowercase=True,
        digits=True,
        symbols=True,
    ):
        groups = []

        if uppercase:
            groups.append(string.ascii_uppercase)
        if lowercase:
            groups.append(string.ascii_lowercase)
        if digits:
            groups.append(string.digits)
        if symbols:
            groups.append(string.punctuation)

        if not groups:
            raise ValueError("Select at least one character type.")

        if length < len(groups):
            raise ValueError("Password length is too short.")

        pool = "".join(groups)

        password = [secrets.choice(group) for group in groups]

        password.extend(
            secrets.choice(pool)
            for _ in range(length - len(password))
        )

        secrets.SystemRandom().shuffle(password)

        return "".join(password)