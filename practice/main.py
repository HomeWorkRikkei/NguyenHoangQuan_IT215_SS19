from fastapi import FastAPI, Depends, HTTPException, status, Query, Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List, Optional

from . import models, schemas, service
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Clinic Management API")

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "detail": "Lỗi dữ liệu: Vi phạm ràng buộc duy nhất (UNIQUE) hoặc khóa ngoại (FOREIGN KEY) không tồn tại.",
            "error_msg": str(exc.orig)
        },
    )

@app.post("/clinics", response_model=schemas.ClinicResponse, status_code=status.HTTP_201_CREATED)
def create_clinic(clinic: schemas.ClinicCreate, db: Session = Depends(get_db)):
    return service.create_clinic(db, clinic)

@app.get("/clinics", response_model=schemas.PaginatedClinicResponse)
def get_clinics(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    total, clinics = service.get_clinics(db, page, limit, search)
    total_pages = (total + limit - 1) // limit
    return {
        "total_records": total,
        "total_pages": total_pages,
        "current_page": page,
        "data": clinics
    }

@app.get("/clinics/{clinic_id}", response_model=schemas.ClinicDetailResponse)
def get_clinic_by_id(clinic_id: int, db: Session = Depends(get_db)):
    clinic = service.get_clinic_by_id(db, clinic_id)
    if not clinic:
        raise HTTPException(status_code=404, detail="Clinic not found")
    return clinic

@app.post("/doctors", response_model=schemas.DoctorResponse, status_code=status.HTTP_201_CREATED)
def create_doctor(doctor: schemas.DoctorCreate, db: Session = Depends(get_db)):
    return service.create_doctor(db, doctor)

@app.get("/doctors", response_model=List[schemas.DoctorResponse])
def get_doctors(clinic_id: Optional[int] = None, db: Session = Depends(get_db)):
    if clinic_id:
        return service.get_doctors_by_clinic(db, clinic_id)
    return {
        "message": "Nothing here"
    }

@app.get("/doctors/{doctor_id}", response_model=schemas.DoctorResponse)
def get_doctor_by_id(doctor_id: int, db: Session = Depends(get_db)):
    doctor = service.get_doctor_by_id(db, doctor_id)
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return doctor

@app.patch("/doctors/{doctor_id}", response_model=schemas.DoctorResponse)
def update_doctor(doctor_id: int, doctor_update: schemas.DoctorUpdate, db: Session = Depends(get_db)):
    updated_doctor = service.update_doctor(db, doctor_id, doctor_update)
    if not updated_doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    return updated_doctor

@app.delete("/licenses/{license_id}")
def delete_license(license_id: int, db: Session = Depends(get_db)):
    success = service.delete_license(db, license_id)
    if not success:
        raise HTTPException(status_code=404, detail="License not found")
    return {"message": "Deleted"}