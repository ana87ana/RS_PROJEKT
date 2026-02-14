from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from sql_modeli import Base, Kino as KinoModel, Dvorana as DvoranaModel, Projekcija as ProjekcijaModel
from models import NovoKino, Kino, NovaDvorana, Dvorana, NovaProjekcija, Projekcija
from crud import (stvori_kino, dohvati_kino_po_nazivu, dohvati_sva_kina, dohvati_kina_u_gradu, stvori_dvoranu, dohvati_dvorane_kina, dohvati_dvoranu,stvori_projekciju, dohvati_projekcije_kina, dohvati_projekciju)
import requests
import json


def grad_postoji(id_grad: int) -> bool:
    try:
        response = requests.get(f"http://gradovi:8002/gradovi/{id_grad}")
        return response.status_code == 200
    except:
        return False


Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/kina", response_model=list[Kino])
def sva_kina(db: Session = Depends(get_db)):
    return dohvati_sva_kina(db)


@app.get("/kina/pretraga", response_model=list[Kino])
def pretrazi_kina(naziv: str, db: Session = Depends(get_db)):
    kina = dohvati_kino_po_nazivu(db, naziv)
    if not kina:
        raise HTTPException(status_code=404, detail="Nema kina s tim nazivom")
    return kina


@app.get("/grad/{id_grad}/kina", response_model=list[Kino])
def kina_u_gradu(id_grad: int, db: Session = Depends(get_db)):
    return dohvati_kina_u_gradu(db, id_grad)


@app.post("/kina", response_model=Kino)
def novo_kino(kino: NovoKino, db: Session = Depends(get_db)):

    if not grad_postoji(kino.id_grad):
        raise HTTPException(status_code=400, detail="Grad ne postoji")

    return stvori_kino(
        db,
        naziv=kino.naziv,
        id_grad=kino.id_grad
    )

@app.get("/kina/{kino_id}", response_model=Kino)
def jedno_kino(kino_id: int, db: Session = Depends(get_db)):
    kino = db.query(KinoModel).filter(KinoModel.id == kino_id).first()
    if not kino:
        raise HTTPException(status_code=404, detail="Kino ne postoji")

    return kino



@app.post("/kina/{kino_id}/dvorane", response_model=Dvorana)
def nova_dvorana(kino_id: int, dvorana: NovaDvorana, db: Session = Depends(get_db)):
    return stvori_dvoranu(db, kino_id, dvorana.naziv, dvorana.sjedala)


@app.get("/kina/{kino_id}/dvorane", response_model=list[Dvorana])
def sve_dvorane(kino_id: int, db: Session = Depends(get_db)):
    dvorane = db.query(DvoranaModel).filter(DvoranaModel.kino_id == kino_id).all()

    for d in dvorane:
        d.sjedala = json.loads(d.sjedala)

    return dvorane


@app.post("/kina/{kino_id}/projekcije", response_model=Projekcija)
def nova_projekcija(kino_id: int, projekcija: NovaProjekcija, db: Session = Depends(get_db)):
    return stvori_projekciju(
        db,
        projekcija.film_id,
        kino_id,
        projekcija.dvorana_id,
        projekcija.vrijeme
    )


@app.get("/kina/{kino_id}/projekcije", response_model=list[Projekcija])
def projekcije_kina(kino_id: int, db: Session = Depends(get_db)):
    projekcije = db.query(ProjekcijaModel).filter(ProjekcijaModel.kino_id == kino_id).all()

    for p in projekcije:
        p.zauzeta_sjedala = json.loads(p.zauzeta_sjedala)

    return projekcije

@app.get("/projekcije/{projekcija_id}", response_model=Projekcija)
def jedna_projekcija(projekcija_id: int, db: Session = Depends(get_db)):
    projekcija = dohvati_projekciju(db, projekcija_id)

    if not projekcija:
        raise HTTPException(status_code=404, detail="Projekcija ne postoji")

    projekcija.zauzeta_sjedala = json.loads(projekcija.zauzeta_sjedala)

    return projekcija

@app.patch("/projekcije/{projekcija_id}/sjedala")
def azuriraj_sjedala(projekcija_id: int, data: dict, db: Session = Depends(get_db)):
    projekcija = db.query(ProjekcijaModel).filter(ProjekcijaModel.id == projekcija_id).first()
    if not projekcija:
        raise HTTPException(status_code=404, detail="Projekcija ne postoji")

    sjedala = data.get("sjedala")
    if not isinstance(sjedala, list):
        raise HTTPException(status_code=400, detail="sjedala mora biti lista stringova")

    projekcija.zauzeta_sjedala = json.dumps(sjedala)
    db.commit()
    db.refresh(projekcija)

    projekcija.zauzeta_sjedala = sjedala

    return projekcija

@app.on_event("startup")
def podatci():
    db = SessionLocal()

    if db.query(KinoModel).count() == 0:
        db.add_all([
            KinoModel(naziv="CineStar Zagreb Branimir", id_grad=1),
            KinoModel(naziv="CineStar Zagreb Avenue Mall", id_grad=1),
            KinoModel(naziv="Kaptol Boutique Cinema", id_grad=1),
            KinoModel(naziv="Cineplexx Zagreb", id_grad=1),

            KinoModel(naziv="CineStar Split Mall of Split", id_grad=2),
            KinoModel(naziv="Kino Karaman", id_grad=2),
            KinoModel(naziv="Kino Bačvice", id_grad=2),

            KinoModel(naziv="CineStar Rijeka Tower Center", id_grad=3),
            KinoModel(naziv="Art-kino Croatia", id_grad=3),

            KinoModel(naziv="CineStar Pula Max City", id_grad=4),
            KinoModel(naziv="Kino Valli", id_grad=4),

            KinoModel(naziv="CineStar Osijek Portanova", id_grad=5),
            KinoModel(naziv="Kino Urania", id_grad=5),

            KinoModel(naziv="Kino Sloboda", id_grad=6),
            KinoModel(naziv="Kino Jadran", id_grad=6),

            KinoModel(naziv="CineStar Varaždin Lumini", id_grad=7),
            KinoModel(naziv="Kino Gaj", id_grad=7),

            KinoModel(naziv="Kino Korzo Gospić", id_grad=8),

            KinoModel(naziv="CineStar Zadar Supernova", id_grad=9),
            KinoModel(naziv="Kino Zadar", id_grad=9),

            KinoModel(naziv="Kino Odeon Šibenik", id_grad=10),
            KinoModel(naziv="Kino Šibenik", id_grad=10),
        ])
        db.commit()

    kina = db.query(KinoModel).all()

    if db.query(DvoranaModel).count() == 0:

        sjedala_mala = [f"A{i}" for i in range(1, 21)]
        sjedala_srednja = [f"B{i}" for i in range(1, 41)]
        sjedala_velika = [f"C{i}" for i in range(1, 81)]

        dvorane = []

        for kino in kina:
            dvorane.extend([
                DvoranaModel(naziv=f"Dvorana 1 - {kino.naziv}", sjedala=json.dumps(sjedala_velika), kino_id=kino.id),
                DvoranaModel(naziv=f"Dvorana 2 - {kino.naziv}", sjedala=json.dumps(sjedala_srednja), kino_id=kino.id),
                DvoranaModel(naziv=f"Dvorana 3 - {kino.naziv}", sjedala=json.dumps(sjedala_mala), kino_id=kino.id),
            ])

        db.add_all(dvorane)
        db.commit()

    dvorane = db.query(DvoranaModel).all()

    if db.query(ProjekcijaModel).count() == 0:

        projekcije = []
        vremena = ["14:00", "17:00", "20:00", "22:30"]

        for d in dvorane:
            for v in vremena:
                projekcije.append(
                    ProjekcijaModel(
                        film_id=((d.id % 20) + 1), 
                        dvorana_id=d.id,
                        kino_id=d.kino_id,
                        vrijeme=v,
                        zauzeta_sjedala=json.dumps([])
                    )
                )

        db.add_all(projekcije)
        db.commit()

    db.close()


