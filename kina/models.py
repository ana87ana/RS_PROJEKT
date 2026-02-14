from pydantic import BaseModel
from pydantic import BaseModel
from typing import List

class NovoKino(BaseModel): 
    naziv: str 
    id_grad: int
    
class Kino(NovoKino): 
    id: int

    model_config = { "from_attributes": True }

class NovaDvorana(BaseModel):
    naziv: str
    sjedala: List[str]

class Dvorana(NovaDvorana):
    id: int
    kino_id: int

    model_config = { "from_attributes": True }

class NovaProjekcija(BaseModel):
    film_id: int
    dvorana_id: int
    vrijeme: str

class Projekcija(NovaProjekcija):
    id: int
    kino_id: int
    zauzeta_sjedala: List[str]

    model_config = { "from_attributes": True }
