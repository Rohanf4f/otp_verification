import random

def generate_otp(length: int = 4) -> str:
    digits = "0123456789"
    otp = "".join(random.choice(digits) for _ in range(length))
    return otp

