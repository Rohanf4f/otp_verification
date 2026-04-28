from datetime import datetime, timedelta, timezone
from jose import jwt

from settings import settings

now_utc = datetime.now(timezone.utc)
    
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = now_utc + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt