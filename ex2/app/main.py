from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db, engine, Base
from app import schemas, service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/clinics", response_model=schemas.ClinicDetailResponse, status_code=status.HTTP_201_CREATED)
def create_clinic_api(clinic: schemas.ClinicCreate, db: Session = Depends(get_db)):
    try:
        return service.create_clinic(db, clinic)
    except Exception:
        raise HTTPException(status_code=400, detail="Error creating clinic")

@app.get("/clinics/{clinic_id}", response_model=schemas.ClinicDetailResponse)
def get_clinic_api(clinic_id: int, db: Session = Depends(get_db)):
    db_clinic = service.get_clinic(db, clinic_id)
    if not db_clinic:
        raise HTTPException(status_code=404, detail="Clinic not found")
    return db_clinic

@app.patch("/doctors/{doctor_id}", response_model=schemas.DoctorResponse)
def update_doctor_api(doctor_id: int, doctor: schemas.DoctorUpdate, db: Session = Depends(get_db)):
    try:
        db_doctor = service.update_doctor(db, doctor_id, doctor)
        if not db_doctor:
            raise HTTPException(status_code=404, detail="Doctor not found")
        return db_doctor
    except Exception:
        raise HTTPException(status_code=400, detail="Error updating doctor")

@app.delete("/licenses/{license_id}", status_code=status.HTTP_200_OK)
def delete_license_api(license_id: int, db: Session = Depends(get_db)):
    try:
        success = service.delete_license(db, license_id)
        if not success:
            raise HTTPException(status_code=404, detail="License not found")
        return {"message": "License hard deleted successfully"}
    except Exception:
        raise HTTPException(status_code=400, detail="Error deleting license")