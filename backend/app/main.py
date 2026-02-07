from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from datetime import date
import os

from .db import engine, Base, SessionLocal
from .models import Vehicle, Client, Contract, BlacklistEntry
from .seed import seed_if_empty

app = FastAPI(title="RentPro Maroc API")

if engine:
    Base.metadata.create_all(bind=engine)

def get_db():
    if not SessionLocal:
        raise RuntimeError("DATABASE_URL missing (add PostgreSQL on Railway)")
    db = SessionLocal()
    try:
        seed_if_empty(db)
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    return {
        "vehicles": db.query(Vehicle).count(),
        "clients": db.query(Client).count(),
        "contracts": db.query(Contract).count(),
        "blacklist": db.query(BlacklistEntry).count(),
        "currency": "MAD",
    }

@app.get("/vehicles")
def list_vehicles(db: Session = Depends(get_db)):
    return db.query(Vehicle).order_by(Vehicle.id.desc()).all()

@app.post("/vehicles")
def create_vehicle(payload: dict, db: Session = Depends(get_db)):
    v = Vehicle(
        brand=payload.get("brand"),
        model=payload.get("model"),
        plate=payload.get("plate"),
        city=payload.get("city","Casablanca"),
        daily_rate_mad=int(payload.get("daily_rate_mad", 350)),
        deposit_mad=int(payload.get("deposit_mad", 2500)),
        status=payload.get("status","available"),
    )
    db.add(v); db.commit(); db.refresh(v)
    return v

@app.get("/clients")
def list_clients(db: Session = Depends(get_db)):
    return db.query(Client).order_by(Client.id.desc()).all()

@app.post("/clients")
def create_client(payload: dict, db: Session = Depends(get_db)):
    c = Client(
        full_name=payload.get("full_name"),
        phone=payload.get("phone"),
        cin=payload.get("cin"),
        city=payload.get("city","Casablanca"),
    )
    db.add(c); db.commit(); db.refresh(c)
    return c

@app.get("/contracts")
def list_contracts(db: Session = Depends(get_db)):
    return db.query(Contract).order_by(Contract.id.desc()).all()

@app.post("/contracts")
def create_contract(payload: dict, db: Session = Depends(get_db)):
    vehicle_id = int(payload.get("vehicle_id"))
    client_id = int(payload.get("client_id"))
    start_date = date.fromisoformat(payload.get("start_date"))
    end_date = date.fromisoformat(payload.get("end_date"))

    v = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not v:
        return {"error": "vehicle not found"}
    days = (end_date - start_date).days
    if days <= 0:
        days = 1
    daily = int(payload.get("daily_rate_mad", v.daily_rate_mad))
    total = days * daily

    ct = Contract(
        vehicle_id=vehicle_id,
        client_id=client_id,
        start_date=start_date,
        end_date=end_date,
        daily_rate_mad=daily,
        total_mad=total,
        status=payload.get("status","active"),
    )
    db.add(ct); db.commit(); db.refresh(ct)
    return ct

@app.get("/blacklist")
def list_blacklist(db: Session = Depends(get_db)):
    return db.query(BlacklistEntry).order_by(BlacklistEntry.id.desc()).all()

@app.post("/blacklist")
def add_blacklist(payload: dict, db: Session = Depends(get_db)):
    bl = BlacklistEntry(
        full_name=payload.get("full_name"),
        cin=payload.get("cin"),
        reason=payload.get("reason","Impayé"),
    )
    db.add(bl); db.commit(); db.refresh(bl)
    return bl

# Serve frontend build (copied to backend/static by Dockerfile)
STATIC_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "static"))
if os.path.isdir(STATIC_DIR):
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")

    @app.get("/{full_path:path}")
    def spa_fallback(full_path: str):
        return FileResponse(os.path.join(STATIC_DIR, "index.html"))
