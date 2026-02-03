from rezervacije import Rezervacija
from pydantic import BaseModel
from typing import Optional

class Korisnik(BaseModel):
    username: str
    email: str
    password : str
    id_grad: Optional[int]
    
class NoviKorisnik(Korisnik):
    id: int