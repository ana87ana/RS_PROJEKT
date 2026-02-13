from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Korisnik, NoviKorisnik, LoginKorisnik
from sql_modeli import Base, User
from crud import stvori_korisnika, auth_korisnik

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/signup", response_model=Korisnik)
def signup(user: NoviKorisnik, db: Session = Depends(get_db)):
    existing = db.query(User).filter(
        (User.username == user.username) |
        (User.email == user.email)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Korisnik već postoji")

    novi_korisnik = stvori_korisnika(
        db,
        username=user.username,
        email=user.email,
        password=user.password,
        grad_id=None
    )
    return novi_korisnik

@app.post("/login", response_model=Korisnik)
def login(user: LoginKorisnik, db: Session = Depends(get_db)):
    auth_user = auth_korisnik(db, user.username, user.password)
    if not auth_user:
        raise HTTPException(status_code=401, detail="Netočna lozinka")
    return auth_user

@app.patch("/promijeni_grad/{korisnik_id}", response_model=Korisnik)
def promjeni_grad(korisnik_id: int, grad_id: int, db: Session = Depends(get_db)):
    korisnik = db.query(User).filter(User.id == korisnik_id).first() 
    if not korisnik: 
        raise HTTPException(status_code=404, detail="Korisnik ne postoji") 
    korisnik.grad_id = grad_id
    db.commit() 
    db.refresh(korisnik) 
    
    return korisnik

@app.get("/korisnici/{id}")
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Korisnik ne postoji")
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "grad_id": user.grad_id
    }

