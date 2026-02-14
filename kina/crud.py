from sqlalchemy.orm import Session
from sql_modeli import Kino, Dvorana, Projekcija
import json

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



def stvori_dvoranu(db: Session, kino_id: int, naziv: str, sjedala: list[str]):
    d = Dvorana(kino_id=kino_id, naziv=naziv, sjedala=json.dumps(sjedala))
    db.add(d)
    db.commit()
    db.refresh(d)
    return d

def dohvati_dvorane_kina(db: Session, kino_id: int):
    return db.query(Dvorana).filter(Dvorana.kino_id == kino_id).all()

def dohvati_dvoranu(db: Session, dvorana_id: int):
    return db.query(Dvorana).filter(Dvorana.id == dvorana_id).first()



def stvori_projekciju(db: Session, film_id: int, kino_id: int, dvorana_id: int, vrijeme: str):
    p = Projekcija(
        film_id=film_id,
        kino_id=kino_id,
        dvorana_id=dvorana_id,
        vrijeme=vrijeme,
        zauzeta_sjedala=json.dumps([])
    )
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

def dohvati_projekcije_kina(db: Session, kino_id: int):
    return db.query(Projekcija).filter(Projekcija.kino_id == kino_id).all()

def dohvati_projekciju(db: Session, projekcija_id: int):
    return db.query(Projekcija).filter(Projekcija.id == projekcija_id).first()
