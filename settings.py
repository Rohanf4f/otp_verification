import os

class Settings:
    SECRET_KEY = os.getenv("SECRET_KEY", "your_secret_key")
    OTP_EXPIRATION_TIME = 300  # OTP expiration time in seconds (5 minutes)
    ACCESS_TOKEN_EXPIRE_MINUTES = 30  # Access token expiration time in minutes
    ALGORITHM = "HS256"

settings = Settings()