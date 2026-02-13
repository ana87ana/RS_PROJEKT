from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from sql_modeli import Base, Grad as GradModel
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
    postoji = db.query(GradModel).filter(GradModel.naziv == grad.naziv).first()
    if postoji:
        raise HTTPException(status_code=400, detail="Grad već postoji")

    return stvori_grad(db, grad.naziv)

@app.on_event("startup")
def podatci():
    db = SessionLocal()
    if db.query(GradModel).count() == 0:
        db.add_all([
            GradModel(naziv="Zagreb"),
            GradModel(naziv="Split"),
            GradModel(naziv="Rijeka"),
            GradModel(naziv="Pula"),
            GradModel(naziv="Osijek"),
            GradModel(naziv="Dubrovnik"),
            GradModel(naziv="Varaždin"),
            GradModel(naziv="Gospić"),
            GradModel(naziv="Zadar"),
            GradModel(naziv="Šibenik")
        ])
        db.commit()
    db.close()

