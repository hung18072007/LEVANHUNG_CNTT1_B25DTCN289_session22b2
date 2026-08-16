from pydantic import BaseModel

class MedicalUserInDB(BaseModel):
    username: str
    hashed_password: str
    role: str 