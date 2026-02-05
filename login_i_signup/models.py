from rezervacije import Rezervacija
from pydantic import BaseModel
from typing import Optional

class NoviKorisnik(BaseModel):
    username: str
    email: str
    password : str
    id_grad: Optional[int]
    
class Korisnik(NoviKorisnik):
    id: int