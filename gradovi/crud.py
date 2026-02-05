from sqlalchemy.orm import Session
from sql_modeli import Grad

def stvori_grad(db: Session, naziv: str):
    grad = Grad(naziv=naziv)
    db.add(grad)
    db.commit()
    db.refresh(grad)
    return grad

def dohvati_grad(db: Session, grad_id: int):
    return db.query(Grad).filter(Grad.id == grad_id).first()

def dohvati_sve_gradove(db: Session):
    return db.query(Grad).all()
