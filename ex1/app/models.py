from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Enum, Float, ForeignKey
import enum
from app.database import Base

class ShipStatus(enum.Enum):
    COMPLETE = 'COMPLETE'
    CANCELED = 'CANCELED'
    PROCESSING = 'PROCESSING'

class WarehouseModel(Base):
    __tablename__ = 'warehouses'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    warehouse_name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    location: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    packages = relationship('PackageModel', back_populates='warehouse', cascade='all, delete-orphan')

class PackageModel(Base):
    __tablename__ = 'packages'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    package_code: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    weight: Mapped[float] = mapped_column(Float, nullable=True)
    warehouse_id: Mapped[int] = mapped_column(Integer, ForeignKey('warehouses.id'), nullable=False)

    warehouse = relationship('WarehouseModel', back_populates='packages')
    waybill = relationship('WaybillModel', back_populates='package', uselist=False)

class WaybillModel(Base):
    __tablename__ = 'waybills'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tracking_number: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    shipping_status: Mapped[ShipStatus] = mapped_column(Enum(ShipStatus), default=ShipStatus.PROCESSING)
    package_id: Mapped[int] = mapped_column(Integer, ForeignKey('packages.id'), unique=True, nullable=False)

    package = relationship('PackageModel', back_populates='waybill')