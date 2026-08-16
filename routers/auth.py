from fastapi import APIRouter, Depends, HTTPException
from schemas import UserRegisterRequest, UserLoginRequest, TokenResponse
from services import register_user, login_user, get_current_user_payload

router = APIRouter(prefix="/api/v1", tags=["MedCare E-Prescription"])

@router.post("/medical/register", status_code=201)
def register(payload: UserRegisterRequest):
    return register_user(payload)

@router.post("/medical/login", response_model=TokenResponse)
def login(payload: UserLoginRequest):
    return login_user(payload)

@router.post("/prescriptions")
def create_prescription(payload: dict = Depends(get_current_user_payload)):
    if payload.get("role") != "doctor":
        raise HTTPException(status_code=403, detail="Không đủ quyền hạn")

    return {
        "message": f"Bác sĩ {payload['sub']} đã tạo đơn thuốc điện tử thành công!",
        "status": "success"
    }

@router.get("/prescriptions/view")
def view_prescription(payload: dict = Depends(get_current_user_payload)):
    role = payload.get("role")
    if role not in ["doctor", "pharmacist"]:
        raise HTTPException(status_code=403, detail="Không đủ quyền hạn truy cập")

    return {
        "message": f"Xin chào {role}: {payload['sub']}. Đã tải danh sách đơn thuốc thành công.",
        "data": [
            {"prescription_id": "PX-1002", "patient_name": "Nguyen Van A", "medicine": "Paracetamol 500mg"}
        ]
    }