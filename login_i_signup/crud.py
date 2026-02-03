from sqlalchemy.orm import Session
from sql_modeli import User
import hashlib

SALT = "lozinka"

def hash_lozinka(password: str) -> str:
    return hashlib.sha256((password + SALT).encode()).hexdigest()

def stvori_korisnika(db: Session, username: str, email: str, password: str, grad_id: int | None):
    hashed = hash_lozinka(password)
    korisnik = User(
        username=username,
        email=email,
        password_hash=hashed,
        grad_id=grad_id
    )
    db.add(korisnik)
    db.commit()
    db.refresh(korisnik)
    return korisnik

def auth_korisnik(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return None
    if user.password_hash != hash_lozinka(password):
        return None
    return user
