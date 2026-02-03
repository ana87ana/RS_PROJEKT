from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Korisnik, NoviKorisnik
from sql_modeli import Base, User
from .crud import create_user, authenticate_user

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/signup", response_model=NoviKorisnik)
def signup(user: NoviKorisnik, db: Session = Depends(get_db)):
    existing = db.query(User).filter(
        (User.username == user.username) |
        (User.email == user.email)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Korisnik već postoji")

    novi_korisnik = create_user(
        db,
        username=user.username,
        email=user.email,
        password=user.password,
        grad_id=user.id_grad
    )
    return novi_korisnik

@app.post("/login", response_model=Korisnik)
def login(user: Korisnik, db: Session = Depends(get_db)):
    auth_user = authenticate_user(db, user.username, user.password)
    if not auth_user:
        raise HTTPException(status_code=401, detail="Netočna lozinka")
    return auth_user
