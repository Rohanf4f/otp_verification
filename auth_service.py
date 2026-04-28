from security import create_access_token

def generate_token(phone_number: str):
    access_token = create_access_token(data={"sub": phone_number})
    return access_token

