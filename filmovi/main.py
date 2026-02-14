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
        ime="Dune: Part Two",
        vrijeme_trajanja=166,
        žanr="Sci-Fi",
        poster="https://upload.wikimedia.org/wikipedia/en/5/5a/Dune_Part_Two_poster.jpg",
        direktor="Denis Villeneuve",
        glumci=json.dumps(["Timothée Chalamet", "Zendaya", "Rebecca Ferguson"]),
        kratki_sadrzaj="Paul Atreides unites with the Fremen to wage war on House Harkonnen.",
        dobna_granica=13
    ),

    FilmModel(
        ime="Inside Out 2",
        vrijeme_trajanja=100,
        žanr="Animation",
        poster="https://upload.wikimedia.org/wikipedia/en/f/f7/Inside_Out_2_poster.jpg",
        direktor="Kelsey Mann",
        glumci=json.dumps(["Amy Poehler", "Maya Hawke"]),
        kratki_sadrzaj="Riley faces new emotions as she enters her teenage years.",
        dobna_granica=7
    ),

    FilmModel(
        ime="Deadpool & Wolverine",
        vrijeme_trajanja=128,
        žanr="Action",
        poster="https://upload.wikimedia.org/wikipedia/en/4/4c/Deadpool_%26_Wolverine_poster.jpg",
        direktor="Shawn Levy",
        glumci=json.dumps(["Ryan Reynolds", "Hugh Jackman"]),
        kratki_sadrzaj="Deadpool teams up with Wolverine in a chaotic multiverse adventure.",
        dobna_granica=16
    ),

    FilmModel(
        ime="Gladiator II",
        vrijeme_trajanja=154,
        žanr="Historical Drama",
        poster="https://upload.wikimedia.org/wikipedia/en/5/5a/Gladiator_II_poster.jpg",
        direktor="Ridley Scott",
        glumci=json.dumps(["Paul Mescal", "Pedro Pascal", "Denzel Washington"]),
        kratki_sadrzaj="A new warrior rises in the Roman Empire.",
        dobna_granica=16
    ),

    FilmModel(
        ime="Moana 2",
        vrijeme_trajanja=112,
        žanr="Animation",
        poster="https://upload.wikimedia.org/wikipedia/en/7/73/Moana_2_poster.jpg",
        direktor="David Derrick Jr.",
        glumci=json.dumps(["Auli'i Cravalho", "Dwayne Johnson"]),
        kratki_sadrzaj="Moana sets sail on a new oceanic adventure.",
        dobna_granica=7
    ),

    FilmModel(
        ime="Joker: Folie à Deux",
        vrijeme_trajanja=138,
        žanr="Drama",
        poster="https://upload.wikimedia.org/wikipedia/en/2/2a/Joker_Folie_%C3%A0_Deux_poster.jpg",
        direktor="Todd Phillips",
        glumci=json.dumps(["Joaquin Phoenix", "Lady Gaga"]),
        kratki_sadrzaj="Arthur Fleck forms a dangerous bond inside Arkham Asylum.",
        dobna_granica=18
    ),

    FilmModel(
        ime="Kung Fu Panda 4",
        vrijeme_trajanja=94,
        žanr="Animation",
        poster="https://upload.wikimedia.org/wikipedia/en/7/7f/Kung_Fu_Panda_4_poster.jpg",
        direktor="Mike Mitchell",
        glumci=json.dumps(["Jack Black", "Awkwafina"]),
        kratki_sadrzaj="Po trains a new Dragon Warrior.",
        dobna_granica=7
    ),

    FilmModel(
        ime="Venom: The Last Dance",
        vrijeme_trajanja=109,
        žanr="Action",
        poster="https://upload.wikimedia.org/wikipedia/en/8/8c/Venom_The_Last_Dance_poster.jpg",
        direktor="Kelly Marcel",
        glumci=json.dumps(["Tom Hardy"]),
        kratki_sadrzaj="Eddie Brock and Venom face their final battle.",
        dobna_granica=13
    ),

    FilmModel(
        ime="Sonic the Hedgehog 3",
        vrijeme_trajanja=118,
        žanr="Adventure",
        poster="https://upload.wikimedia.org/wikipedia/en/5/5c/Sonic_the_Hedgehog_3_poster.jpg",
        direktor="Jeff Fowler",
        glumci=json.dumps(["Ben Schwartz", "Idris Elba", "Jim Carrey"]),
        kratki_sadrzaj="Sonic faces a powerful new enemy.",
        dobna_granica=7
    ),

    FilmModel(
        ime="Wicked",
        vrijeme_trajanja=150,
        žanr="Musical",
        poster="https://upload.wikimedia.org/wikipedia/en/3/3c/Wicked_%282024_film%29_poster.png",
        direktor="Jon M. Chu",
        glumci=json.dumps(["Ariana Grande", "Cynthia Erivo"]),
        kratki_sadrzaj="The untold story of the witches of Oz.",
        dobna_granica=7
    ),

    FilmModel(
        ime="Mission: Impossible – Dead Reckoning Part Two",
        vrijeme_trajanja=156,
        žanr="Action",
        poster="https://upload.wikimedia.org/wikipedia/en/1/1f/Mission_Impossible_%E2%80%93_The_Final_Reckoning_Poster.jpg",
        direktor="Christopher McQuarrie",
        glumci=json.dumps(["Tom Cruise", "Hayley Atwell"]),
        kratki_sadrzaj="Ethan Hunt faces his most dangerous mission yet.",
        dobna_granica=13
    ),

    FilmModel(
        ime="Spider-Man: Beyond the Spider-Verse",
        vrijeme_trajanja=142,
        žanr="Animation",
        poster="https://upload.wikimedia.org/wikipedia/en/9/9b/Spider-Man_Beyond_the_Spider-Verse_poster.jpg",
        direktor="Joaquim Dos Santos",
        glumci=json.dumps(["Shameik Moore", "Hailee Steinfeld"]),
        kratki_sadrzaj="Miles Morales continues his multiverse adventure.",
        dobna_granica=7
    ),

    FilmModel(
        ime="The Mandalorian & Grogu",
        vrijeme_trajanja=140,
        žanr="Sci-Fi",
        poster="https://upload.wikimedia.org/wikipedia/en/4/4c/The_Mandalorian_and_Grogu_poster.jpg",
        direktor="Jon Favreau",
        glumci=json.dumps(["Pedro Pascal"]),
        kratki_sadrzaj="Mando and Grogu face a new galactic threat.",
        dobna_granica=13
    ),

    FilmModel(
        ime="Frozen III",
        vrijeme_trajanja=120,
        žanr="Animation",
        poster="https://upload.wikimedia.org/wikipedia/en/3/3f/Frozen_III_poster.jpg",
        direktor="Chris Buck",
        glumci=json.dumps(["Idina Menzel", "Kristen Bell"]),
        kratki_sadrzaj="Elsa and Anna face a new magical mystery.",
        dobna_granica=7
    ),

    FilmModel(
        ime="John Wick: Chapter 5",
        vrijeme_trajanja=155,
        žanr="Action",
        poster="https://upload.wikimedia.org/wikipedia/en/7/7a/John_Wick_5_poster.jpg",
        direktor="Chad Stahelski",
        glumci=json.dumps(["Keanu Reeves"]),
        kratki_sadrzaj="John Wick is pulled back into the underworld once more.",
        dobna_granica=18
    ),

    FilmModel(
        ime="The Matrix Resurrections",
        vrijeme_trajanja=148,
        žanr="Sci-Fi",
        poster="https://upload.wikimedia.org/wikipedia/en/5/50/The_Matrix_Resurrections_poster.jpg",
        direktor="Lana Wachowski",
        glumci=json.dumps(["Keanu Reeves", "Carrie-Anne Moss"]),
        kratki_sadrzaj="Neo returns to the Matrix to face a new threat.",
        dobna_granica=16
    ),

    FilmModel(
        ime="The Lord of the Rings: The War of the Rohirrim",
        vrijeme_trajanja=130,
        žanr="Fantasy",
        poster="https://upload.wikimedia.org/wikipedia/en/8/8e/The_Lord_of_the_Rings_The_War_of_the_Rohirrim_poster.jpg",
        direktor="Kenji Kamiyama",
        glumci=json.dumps(["Brian Cox", "Miranda Otto"]),
        kratki_sadrzaj="The legendary Helm Hammerhand defends Rohan from invaders.",
        dobna_granica=13
    ),
])
        db.commit()
    db.close()
