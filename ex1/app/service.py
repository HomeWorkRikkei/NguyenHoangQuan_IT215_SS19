from sqlalchemy.orm import Session
from app import models, schemas

def create_warehouse(db: Session, warehouse: dict):
    try:
        db_warehouse = models.WarehouseModel(**warehouse)
        db.add(db_warehouse)
        db.commit()
        db.refresh(db_warehouse)
        return db_warehouse
    except Exception as e:
        db.rollback()
        raise e

def get_warehouse(db: Session, warehouse_id: int):
    return db.query(models.WarehouseModel).filter(models.WarehouseModel.id == warehouse_id).first()

def update_package(db: Session, package_id: int, package_data: schemas.PackageUpdate):
    try:
        db_package = db.query(models.PackageModel).filter(models.PackageModel.id == package_id).first()
        if not db_package:
            return None
        
        update_dict = package_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(db_package, key, value)
            
        db.commit()
        db.refresh(db_package)
        return db_package
    except Exception as e:
        db.rollback()
        raise e

def delete_waybill(db: Session, waybill_id: int):
    try:
        db_waybill = db.query(models.WaybillModel).filter(models.WaybillModel.id == waybill_id).first()
        if not db_waybill:
            return False
        db.delete(db_waybill)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e