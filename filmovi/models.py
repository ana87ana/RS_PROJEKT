from pydantic import BaseModel

class NoviFilm(BaseModel):
    ime: str
    vrijeme_trajanja: int
    žanr: str
    poster: str
    direktor: str
    glumci: list[str]
    kratki_sadrzaj: str
    dobna_granica: str
    

class Film(NoviFilm):
    id: int

    class Config:
        orm_mode = True
