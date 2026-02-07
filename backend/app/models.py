from sqlalchemy import Column, Integer, String, Date, ForeignKey
from .db import Base

class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    plate = Column(String, unique=True, nullable=False)
    city = Column(String, nullable=False)
    daily_rate_mad = Column(Integer, nullable=False)
    deposit_mad = Column(Integer, nullable=False)
    status = Column(String, default="available")

class Client(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    cin = Column(String, unique=True, nullable=False)
    city = Column(String, nullable=False)

class Contract(Base):
    __tablename__ = "contracts"
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    daily_rate_mad = Column(Integer, nullable=False)
    total_mad = Column(Integer, nullable=False)
    status = Column(String, default="active")

class BlacklistEntry(Base):
    __tablename__ = "blacklist"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    cin = Column(String, nullable=False)
    reason = Column(String, nullable=False)
