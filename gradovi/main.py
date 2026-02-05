from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from sql_modeli import Base, Grad
from models import Grad, NoviGrad
from crud import stvori_grad, dohvati_grad, dohvati_sve_gradove

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/gradovi", response_model=list[Grad])
def svi_gradovi(db: Session = Depends(get_db)):
    return dohvati_sve_gradove(db)


@app.get("/gradovi/{grad_id}", response_model=Grad)
def jedan_grad(grad_id: int, db: Session = Depends(get_db)):
    grad = dohvati_grad(db, grad_id)
    if not grad:
        raise HTTPException(status_code=404, detail="Grad ne postoji")
    return grad

@app.post("/gradovi", response_model=Grad)
def novi_grad(grad: NoviGrad, db: Session = Depends(get_db)):
    postoji = db.query(Grad).filter(Grad.naziv == grad.naziv).first()
    if postoji:
        raise HTTPException(status_code=400, detail="Grad već postoji")

    return stvori_grad(db, grad.naziv)
