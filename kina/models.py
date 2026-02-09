from pydantic import BaseModel
from ..filmovi import Film
class Kino(BaseModel):
    naziv: str
    id_grad: int
    filmovi: list[Film]
    
class Dvorana(BaseModel):
    naziv: str
    sjedala: list[str]
    
class Projekcija(BaseModel):
    id: int
    film_id: int
    kino_id: int
    dvorana_id: int
    vrijeme: str 
    zauzeta_sjedala: list[str]

    