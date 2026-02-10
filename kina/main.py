from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from sql_modeli import Base, Kino as KinoModel
from models import NovoKino, Kino
from crud import stvori_kino, dohvati_kino_po_nazivu, dohvati_sva_kina, dohvati_kina_u_gradu
from services import grad_postoji
import requests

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
