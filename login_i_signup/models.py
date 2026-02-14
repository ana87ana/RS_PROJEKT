from pydantic import BaseModel, EmailStr, validator
from typing import Optional

class LoginKorisnik(BaseModel):
    username: str
    password: str

    @validator("password")
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Lozinka mora imati barem 8 znakova")
        if not any(ch.isdigit() for ch in v):
            raise ValueError("Lozinka mora sadržavati barem jedan broj")
        return v

class NoviKorisnik(LoginKorisnik):
    email: EmailStr  

class Korisnik(BaseModel):
    id: int
    username: str
    email: EmailStr
    grad_id: Optional[int]

    model_config = {"from_attributes": True}
