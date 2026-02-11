from sqlalchemy.orm import Session
from sql_modeli import Rezervacija
import json

def stvori_rezervaciju(db: Session, korisnik_id: int, projekcija_id: int, sjedala: list[str]):
    r = Rezervacija(
        korisnik_id=korisnik_id,
        projekcija_id=projekcija_id,
        sjedala=json.dumps(sjedala)
    )
    db.add(r)
    db.commit()
    db.refresh(r)
    return r

def dohvati_rezervacije_korisnika(db: Session, korisnik_id: int):
    return db.query(Rezervacija).filter(Rezervacija.korisnik_id == korisnik_id).all()

def dohvati_rezervacije_projekcije(db: Session, projekcija_id: int):
    return db.query(Rezervacija).filter(Rezervacija.projekcija_id == projekcija_id).all()
