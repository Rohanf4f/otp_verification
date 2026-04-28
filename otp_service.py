from redis_client import redis_client
from otp import generate_otp
from hashing import hash_password, verify_password
from settings import settings


def send_otp(phone_number: str) -> str:
    otp = generate_otp()
    hashed_otp = hash_password(otp)
    redis_client.setex(phone_number, settings.OTP_EXPIRATION_TIME, hashed_otp)
    # Here you would integrate with an SMS service to send the OTP to the user's phone number
    print(f"OTP for {phone_number}: {otp}")  # For demonstration purposes only
    return otp

def verify_otp(phone_number: str, otp: str) -> bool:
    hashed_otp = redis_client.get(phone_number)
    if hashed_otp and verify_password(otp, hashed_otp):
        redis_client.delete(phone_number)  # OTP is valid, remove it from Redis
        return True
    return False


