from pydantic import BaseModel
from typing import Optional

class LoginKorisnik(BaseModel):
    username: str
    password: str
class NoviKorisnik(LoginKorisnik):
    email: str
class Korisnik(BaseModel):
    id: int
    username: str
    email: str
    grad_id: Optional[int]
    
    model_config = { "from_attributes": True }