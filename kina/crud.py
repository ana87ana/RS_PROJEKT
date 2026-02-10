from sqlalchemy.orm import Session
from sql_modeli import Kino

def stvori_kino(db: Session, naziv: str, id_grad: int):
    kino = Kino(naziv=naziv, id_grad=id_grad)
    db.add(kino)
    db.commit()
    db.refresh(kino)
    return kino

def dohvati_kino_po_nazivu(db: Session, naziv: str):
    return db.query(Kino).filter(Kino.naziv.ilike(f"%{naziv}%")).all()

def dohvati_sva_kina(db: Session):
    return db.query(Kino).all()

def dohvati_kina_u_gradu(db: Session, id_grad: int):
    return db.query(Kino).filter(Kino.id_grad == id_grad).all()
