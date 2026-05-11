import pyotp


def generate_mfa_secret() -> str:
    return pyotp.random_base32()


def get_current_otp(secret: str) -> str:
    return pyotp.TOTP(secret).now()


def verify_mfa_code(secret: str, code: str) -> bool:
    if not secret or not code:
        return False
    return pyotp.TOTP(secret).verify(code, valid_window=1)
