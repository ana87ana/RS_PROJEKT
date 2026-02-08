from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from sql_modeli import Base, Film as FilmModel
from models import NoviFilm, Film
from crud import stvori_film, dohvati_film, dohvati_sve_filmove

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/filmovi", response_model=list[Film])
def svi_filmovi(db: Session = Depends(get_db)):
    return dohvati_sve_filmove(db)

@app.get("/filmovi/{film_id}", response_model=Film)
def get_film(film_id: int, db: Session = Depends(get_db)):
    film = dohvati_film(db, film_id)
    if not film:
        raise HTTPException(status_code=404, detail="Film ne postoji")
    return film

@app.post("/filmovi", response_model=Film)
def post_film(film: NoviFilm, db: Session = Depends(get_db)):
    return stvori_film(
        db,
        ime=film.ime,
        vrijeme_trajanja=film.vrijeme_trajanja,
        žanr=film.žanr,
        poster=film.poster,
        direktor=film.direktor,
        glumci=film.glumci,
        kratki_sadrzaj=film.kratki_sadrzaj,
        dobna_granica=film.dobna_granica
    )
