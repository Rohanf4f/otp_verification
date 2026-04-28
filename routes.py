from fastapi import APIRouter

from auth import OTPRequest, OTPVerifyRequest
from auth_service import generate_token
from otp import generate_otp
from otp_service import send_otp



auth_router = APIRouter()

@auth_router.post("/request-otp")
async def request_otp(request: OTPRequest):
    send_otp(request.phone_number)
    return {"message": "OTP sent successfully"}
    
@auth_router.post("/verify-otp")
async def verify_otp(request: OTPVerifyRequest):
    if verify_otp(request.phone_number, request.otp):
        token = generate_token(request.phone_number)
        return {"access_token": token, "token_type": "bearer"}
    return {"message": "Invalid OTP"}
