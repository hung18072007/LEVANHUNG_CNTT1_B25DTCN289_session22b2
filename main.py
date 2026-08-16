from fastapi import FastAPI
from routers import medical_router

app = FastAPI(title="MedCare E-Prescription Authentication API")

app.include_router(medical_router)