from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from sql_modeli import Base
from models import NovaRezervacija, Rezervacija
from crud import stvori_rezervaciju,dohvati_rezervacije_korisnika, dohvati_rezervacije_projekcije
import requests
import json

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def korisnik_postoji(korisnik_id: int) -> bool:
    try:
        r = requests.get(f"http://login_i_signup:8001/korisnici/{korisnik_id}")
        return r.status_code == 200
    except:
        return False


def projekcija_postoji(projekcija_id: int):
    try:
        r = requests.get(f"http://kina:8004/projekcije/{projekcija_id}")
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None


@app.post("/rezervacije", response_model=Rezervacija)
def nova_rezervacija(rez: NovaRezervacija, db: Session = Depends(get_db)):

    if not korisnik_postoji(rez.korisnik_id):
        raise HTTPException(status_code=400, detail="Korisnik ne postoji")

    projekcija = projekcija_postoji(rez.projekcija_id)
    if not projekcija:
        raise HTTPException(status_code=400, detail="Projekcija ne postoji")

    zauzeta = projekcija["zauzeta_sjedala"]
    for s in rez.sjedala:
        if s in zauzeta:
            raise HTTPException(status_code=400, detail=f"Sjedalo {s} je već zauzeto")

    novo_stanje = zauzeta + rez.sjedala
    requests.patch(
        f"http://kina:8004/projekcije/{rez.projekcija_id}/sjedala",
        json={"sjedala": novo_stanje}
    )

    rez_obj = stvori_rezervaciju(
    db,
    korisnik_id=rez.korisnik_id,
    projekcija_id=rez.projekcija_id,
    sjedala=rez.sjedala
)
    rez_obj.sjedala = rez.sjedala

    return rez_obj


@app.get("/rezervacije/korisnik/{korisnik_id}", response_model=list[Rezervacija])
def rezervacije_korisnika(korisnik_id: int, db: Session = Depends(get_db)):
    rezervacije = dohvati_rezervacije_korisnika(db, korisnik_id)

    for r in rezervacije:
        r.sjedala = json.loads(r.sjedala)

    return rezervacije

