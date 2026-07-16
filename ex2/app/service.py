from sqlalchemy.orm import Session
from app import models, schemas

def create_clinic(db: Session, clinic: schemas.ClinicCreate):
    try:
        db_clinic = models.Clinic(**clinic.model_dump())
        db.add(db_clinic)
        db.commit()
        db.refresh(db_clinic)
        return db_clinic
    except Exception as e:
        db.rollback()
        raise e

def get_clinic(db: Session, clinic_id: int):
    return db.query(models.Clinic).filter(models.Clinic.id == clinic_id).first()

def update_doctor(db: Session, doctor_id: int, doctor_data: schemas.DoctorUpdate):
    try:
        db_doctor = db.query(models.Doctor).filter(models.Doctor.id == doctor_id).first()
        if not db_doctor:
            return None
        
        update_dict = doctor_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(db_doctor, key, value)
            
        db.commit()
        db.refresh(db_doctor)
        return db_doctor
    except Exception as e:
        db.rollback()
        raise e

def delete_license(db: Session, license_id: int):
    try:
        db_license = db.query(models.License).filter(models.License.id == license_id).first()
        if not db_license:
            return False
        db.delete(db_license)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e