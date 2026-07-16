from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db, engine, Base
from app import schemas, service

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/warehouses", response_model=schemas.WarehouseDetailResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse_api(warehouse: schemas.WarehouseCreate, db: Session = Depends(get_db)):
    try:
        return service.create_warehouse(db, warehouse.model_dump())
    except Exception as e:
        print(e)
        raise HTTPException(status_code=400, detail="Error creating warehouse")

@app.get("/warehouses/{warehouse_id}", response_model=schemas.WarehouseDetailResponse)
def get_warehouse_api(warehouse_id: int, db: Session = Depends(get_db)):
    db_warehouse = service.get_warehouse(db, warehouse_id)
    if not db_warehouse:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return db_warehouse

@app.patch("/packages/{package_id}", response_model=schemas.PackageResponse)
def update_package_api(package_id: int, package: schemas.PackageUpdate, db: Session = Depends(get_db)):
    try:
        db_package = service.update_package(db, package_id, package)
        if not db_package:
            raise HTTPException(status_code=404, detail="Package not found")
        return db_package
    except Exception as e:
        print(e)
        raise HTTPException(status_code=400, detail="Error updating package")

@app.delete("/waybills/{waybill_id}", status_code=status.HTTP_200_OK)
def delete_waybill_api(waybill_id: int, db: Session = Depends(get_db)):
    try:
        success = service.delete_waybill(db, waybill_id)
        if not success:
            raise HTTPException(status_code=404, detail="Waybill not found")
        return {"message": "Waybill hard deleted successfully"}
    except Exception:
        raise HTTPException(status_code=400, detail="Error deleting waybill")