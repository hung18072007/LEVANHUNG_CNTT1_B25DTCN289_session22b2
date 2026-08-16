from fastapi import HTTPException, Header
from database import db_users
from models import MedicalUserInDB
from schemas import UserRegisterRequest, UserLoginRequest, TokenResponse
from sercurity import hash_password, verify_password, create_access_token, decode_access_token

def register_user(payload: UserRegisterRequest):
    if payload.username in db_users:
        raise HTTPException(status_code=400, detail="Tài khoản nhân viên y tế đã tồn tại")

    hashed_pwd = hash_password(payload.password)
    db_users[payload.username] = MedicalUserInDB(
        username=payload.username,
        hashed_password=hashed_pwd,
        role=payload.role
    )
    return {"message": "Đăng ký tài khoản nhân viên y tế thành công"}

def login_user(payload: UserLoginRequest) -> TokenResponse:
    user = db_users.get(payload.username)

    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Thông tin đăng nhập không chính xác")

    token = create_access_token(data={"sub": user.username, "role": user.role})
    return TokenResponse(access_token=token, token_type="bearer")

def get_current_user_payload(authorization: str = Header(None)) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Thiếu hoặc sai định dạng Authorization header")

    token = authorization.split(" ")[1]
    payload = decode_access_token(token)

    if not payload or "sub" not in payload or "role" not in payload:
        raise HTTPException(status_code=401, detail="Token không hợp lệ hoặc đã hết hạn")

    return payload