from pydantic import BaseModel
from typing import Literal

class UserRegisterRequest(BaseModel):
    username: str
    password: str
    role: Literal["doctor", "pharmacist"]

class UserResponse(BaseModel):
    username: str
    role: str