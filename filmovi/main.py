from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
import json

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
    filmovi = dohvati_sve_filmove(db)
    for f in filmovi:
        f.glumci = json.loads(f.glumci)
    return filmovi


@app.get("/filmovi/{film_id}", response_model=Film)
def get_film(film_id: int, db: Session = Depends(get_db)):
    film = dohvati_film(db, film_id)
    if not film:
        raise HTTPException(status_code=404, detail="Film ne postoji")

    film.glumci = json.loads(film.glumci)
    return film


@app.post("/filmovi", response_model=Film)
def post_film(film: NoviFilm, db: Session = Depends(get_db)):
    postoji = db.query(FilmModel).filter(FilmModel.ime == film.ime).first()
    if postoji:
        raise HTTPException(status_code=400, detail="Film već postoji")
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

@app.on_event("startup")
def podatci():
    db = SessionLocal()
    if db.query(FilmModel).count() == 0:
        db.add_all([

            FilmModel(
                ime="Captain America: Brave New World",
                vrijeme_trajanja=130,
                žanr="Action",
                poster="https://image.tmdb.org/t/p/w1280/iZeDBrKPB3OHu2ewJrq1SGG3qEh.jpg",
                direktor="Julius Onah",
                glumci=json.dumps(["Anthony Mackie", "Harrison Ford"]),
                kratki_sadrzaj="Sam Wilson takes up the mantle of Captain America.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Thunderbolts",
                vrijeme_trajanja=140,
                žanr="Action",
                poster="https://image.tmdb.org/t/p/w500/m9EtP1Yrzv6v7dMaC9mRaGhd1um.jpg",
                direktor="Jake Schreier",
                glumci=json.dumps(["Florence Pugh", "Sebastian Stan"]),
                kratki_sadrzaj="A team of antiheroes embark on covert missions.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Superman",
                vrijeme_trajanja=150,
                žanr="Action",
                poster="https://image.tmdb.org/t/p/w1280/bgLY3aTdDehfWGn5ByWFH3qYNkD.jpg",
                direktor="James Gunn",
                glumci=json.dumps(["David Corenswet", "Rachel Brosnahan"]),
                kratki_sadrzaj="Clark Kent balances Kryptonian heritage and humanity.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Fantastic Four",
                vrijeme_trajanja=140,
                žanr="Sci-Fi",
                poster="https://image.tmdb.org/t/p/w1280/mlvKFYh8vJHigvsgRtO6LilZcwW.jpg",
                direktor="Matt Shakman",
                glumci=json.dumps(["Pedro Pascal", "Vanessa Kirby"]),
                kratki_sadrzaj="Marvel's first family joins the MCU.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Avatar 3",
                vrijeme_trajanja=190,
                žanr="Sci-Fi",
                poster="https://image.tmdb.org/t/p/w1280/mh7SFa7NJZOkwEea2M4tYun4k4p.jpg",
                direktor="James Cameron",
                glumci=json.dumps(["Sam Worthington", "Zoe Saldana"]),
                kratki_sadrzaj="The story of Pandora continues.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Mission: Impossible 8",
                vrijeme_trajanja=160,
                žanr="Action",
                poster="https://image.tmdb.org/t/p/w1280/4MSDlIo74Xx0ZXOt0L5wea39Zaq.jpg",
                direktor="Christopher McQuarrie",
                glumci=json.dumps(["Tom Cruise"]),
                kratki_sadrzaj="Ethan Hunt faces his most dangerous mission yet.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Jurassic World 4",
                vrijeme_trajanja=145,
                žanr="Adventure",
                poster="https://image.tmdb.org/t/p/w1280/p9TxcK2auGdcJ5Z2jLHhbfFobj4.jpg",
                direktor="Gareth Edwards",
                glumci=json.dumps(["Scarlett Johansson"]),
                kratki_sadrzaj="A new era of dinosaurs begins.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Blade",
                vrijeme_trajanja=135,
                žanr="Action",
                poster="https://image.tmdb.org/t/p/w1280/qctzZ0LmG88k2DGqNMFTUW2wXo2.jpg",
                direktor="Yann Demange",
                glumci=json.dumps(["Mahershala Ali"]),
                kratki_sadrzaj="The vampire hunter enters the MCU.",
                dobna_granica=16
            ),

            FilmModel(
                ime="Tron: Ares",
                vrijeme_trajanja=130,
                žanr="Sci-Fi",
                poster="https://image.tmdb.org/t/p/w1280/chpWmskl3aKm1aTZqUHRCtviwPy.jpg",
                direktor="Joachim Rønning",
                glumci=json.dumps(["Jared Leto"]),
                kratki_sadrzaj="A new program enters the real world.",
                dobna_granica=13
            ),

            FilmModel(
                ime="Snow White",
                vrijeme_trajanja=110,
                žanr="Fantasy",
                poster="https://image.tmdb.org/t/p/w1280/sCZFliVXMVMxt9Vwj27aXjVh3CL.jpg",
                direktor="Marc Webb",
                glumci=json.dumps(["Rachel Zegler", "Gal Gadot"]),
                kratki_sadrzaj="Live-action adaptation of the Disney classic.",
                dobna_granica=7
            ),

            FilmModel(
                ime="How to Train Your Dragon (Live-Action)",
                vrijeme_trajanja=125,
                žanr="Adventure",
                poster="https://image.tmdb.org/t/p/w1280/eYeFyVj1uq2o41muc9mkxBolsJ3.jpg",
                direktor="Dean DeBlois",
                glumci=json.dumps(["Mason Thames"]),
                kratki_sadrzaj="Live-action remake of the beloved animated film.",
                dobna_granica=7
            ),

            FilmModel(
                ime="Mickey 17",
                vrijeme_trajanja=137,
                žanr="Sci-Fi",
                poster="https://image.tmdb.org/t/p/w1280/z50xgEUYKUMozj6wmPGGJLrTvDg.jpg",
                direktor="Bong Joon-ho",
                glumci=json.dumps(["Robert Pattinson"]),
                kratki_sadrzaj="A disposable employee is sent on dangerous missions.",
                dobna_granica=16
            ),

            FilmModel(
                ime="Paddington in Peru",
                vrijeme_trajanja=105,
                žanr="Family",
                poster="https://image.tmdb.org/t/p/w1280/vA6S80mttJwVTU06Ykgpl1fKCJr.jpg",
                direktor="Dougal Wilson",
                glumci=json.dumps(["Ben Whishaw"]),
                kratki_sadrzaj="Paddington returns to Peru.",
                dobna_granica=7
            ),

            FilmModel(
                ime="Zootopia 2",
                vrijeme_trajanja=105,
                žanr="Animation",
                poster="https://image.tmdb.org/t/p/w1280/vODtZ3igGMhpcfZIATnA3geKJ4I.jpg",
                direktor="Jared Bush",
                glumci=json.dumps(["Ginnifer Goodwin"]),
                kratki_sadrzaj="Judy and Nick take on a new case.",
                dobna_granica=7
            ),

            FilmModel(
                ime="Elio",
                vrijeme_trajanja=100,
                žanr="Animation",
                poster="https://image.tmdb.org/t/p/w1280/5PgX1EtczFm13hFYzMHT0HXjCNW.jpg",
                direktor="Adrian Molina",
                glumci=json.dumps(["America Ferrera"]),
                kratki_sadrzaj="A boy becomes Earth's ambassador to aliens.",
                dobna_granica=7
            ),

            FilmModel(
                ime="The Amateur",
                vrijeme_trajanja=120,
                žanr="Thriller",
                poster="https://image.tmdb.org/t/p/w1280/uHzNztSBzonSatB7uBy0YzyfKk3.jpg",
                direktor="James Hawes",
                glumci=json.dumps(["Rami Malek"]),
                kratki_sadrzaj="A CIA analyst seeks revenge.",
                dobna_granica=16
            ),

            FilmModel(
                ime="Ballerina",
                vrijeme_trajanja=125,
                žanr="Action",
                poster="https://image.tmdb.org/t/p/w1280/4WoWInEPWUjw5oKISbRPfjXVeSR.jpg",
                direktor="Len Wiseman",
                glumci=json.dumps(["Ana de Armas"]),
                kratki_sadrzaj="A John Wick spin-off.",
                dobna_granica=16
            ),

            FilmModel(
                ime="Gladiator 2",
                vrijeme_trajanja=160,
                žanr="Action",
                poster="https://image.tmdb.org/t/p/w1280/o010rnqf6sGfJzMasIKYseCn4k4.jpg",
                direktor="Ridley Scott",
                glumci=json.dumps(["Paul Mescal"]),
                kratki_sadrzaj="The legacy of Maximus continues.",
                dobna_granica=16
            ),

            FilmModel(
                ime="Five Nights at Freddy's 2",
                vrijeme_trajanja=110,
                žanr="Horror",
                poster="https://image.tmdb.org/t/p/w1280/o0wRZ362di7mj6Gu3hTJK84wn13.jpg",
                direktor="Emma Tammi",
                glumci=json.dumps(["Josh Hutcherson"]),
                kratki_sadrzaj="The animatronic nightmare returns.",
                dobna_granica=16
            ),

        ])

        db.commit()

    db.close()

