from sqlalchemy.orm import Session
from sql_modeli import Film
import json

def stvori_film(
    db: Session,
    ime: str,
    vrijeme_trajanja: int,
    žanr: str,
    poster: str,
    direktor: str,
    glumci: list[str],
    kratki_sadrzaj: str,
    dobna_granica: str
):
    film = Film(
        ime=ime,
        vrijeme_trajanja=vrijeme_trajanja,
        žanr=žanr,
        poster=poster,
        direktor=direktor,
        glumci=json.dumps(glumci),  
        kratki_sadrzaj=kratki_sadrzaj,
        dobna_granica=dobna_granica
    )

    db.add(film)
    db.commit()
    db.refresh(film)
    return film


def dohvati_film(db: Session, film_id: int):
    film = db.query(Film).filter(Film.id == film_id).first()
    return film


def dohvati_sve_filmove(db: Session):
    return db.query(Film).all()
