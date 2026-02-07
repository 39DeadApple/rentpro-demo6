import random
from datetime import date, timedelta
from sqlalchemy.orm import Session
from .models import Vehicle, Client, Contract, BlacklistEntry

MOROCCAN_FIRST = ["Sara","Yassine","Hajar","Ayoub","Imane","Hamza","Salma","Omar","Nada","Soufiane","Khadija","Rania","Anas","Meryem"]
MOROCCAN_LAST = ["Ettounsi","El Amrani","Bennis","Aït Lahcen","Benjelloun","El Idrissi","Chraibi","Ouazzani","Tazi","Lahlou","Berrada","El Fassi"]
CITIES = ["Casablanca","Rabat","Marrakech","Tanger","Agadir","Fès","Oujda","Meknès","Kénitra","Tétouan"]
VEHICLES = [("Dacia","Duster"),("Dacia","Logan"),("Renault","Clio"),("Renault","Megane"),("Hyundai","i10"),("Peugeot","208"),("Peugeot","301"),("Kia","Picanto"),("Toyota","Yaris")]
REASONS = ["Impayé","Dégâts véhicule","Fraude documents","Retard répétitif","Litige contrat"]

def _rand_phone():
    return "+212 6{}{} {}{} {}{} {}{}".format(
        random.randint(0,9), random.randint(0,9),
        random.randint(0,9), random.randint(0,9),
        random.randint(0,9), random.randint(0,9),
        random.randint(0,9), random.randint(0,9),
    )

def _rand_cin():
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "{}{}{:06d}".format(random.choice(letters), random.choice(letters), random.randint(0, 999999))

def _rand_plate():
    return f"{random.randint(1000,99999)}-{random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}-{random.randint(1,9)}"

def seed_if_empty(db: Session):
    if db.query(Vehicle).count() > 0:
        return

    vehicles = []
    for _ in range(10):
        brand, model = random.choice(VEHICLES)
        v = Vehicle(
            brand=brand,
            model=model,
            plate=_rand_plate(),
            city=random.choice(CITIES),
            daily_rate_mad=random.choice([250,300,350,400,450,500,600]),
            deposit_mad=random.choice([1500,2000,2500,3000,3500]),
            status=random.choice(["available","available","rented","maintenance"]),
        )
        vehicles.append(v)
        db.add(v)

    clients = []
    for _ in range(8):
        c = Client(
            full_name=f"{random.choice(MOROCCAN_FIRST)} {random.choice(MOROCCAN_LAST)}",
            phone=_rand_phone(),
            cin=_rand_cin(),
            city=random.choice(CITIES),
        )
        clients.append(c)
        db.add(c)

    db.commit()

    for _ in range(5):
        v = random.choice(vehicles)
        c = random.choice(clients)
        start = date.today() - timedelta(days=random.randint(0, 20))
        days = random.randint(2, 7)
        end = start + timedelta(days=days)
        total = days * v.daily_rate_mad
        db.add(Contract(
            vehicle_id=v.id,
            client_id=c.id,
            start_date=start,
            end_date=end,
            daily_rate_mad=v.daily_rate_mad,
            total_mad=total,
            status=random.choice(["active","finished","active"]),
        ))

    for _ in range(3):
        db.add(BlacklistEntry(
            full_name=f"{random.choice(MOROCCAN_FIRST)} {random.choice(MOROCCAN_LAST)}",
            cin=_rand_cin(),
            reason=random.choice(REASONS),
        ))

    db.commit()
