from pydantic import BaseModel
from typing import List

class NovaRezervacija(BaseModel):
    korisnik_id: int
    projekcija_id: int
    sjedala: List[str]

class Rezervacija(NovaRezervacija):
    id: int

    model_config = { "from_attributes": True }
