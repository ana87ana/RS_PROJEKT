from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base
import json

Base = declarative_base()

class Rezervacija(Base):
    __tablename__ = "rezervacije"

    id = Column(Integer, primary_key=True, index=True)
    korisnik_id = Column(Integer, index=True)
    projekcija_id = Column(Integer, index=True)
    sjedala = Column(Text)  # JSON list

    def set_sjedala(self, lista):
        self.sjedala = json.dumps(lista)

    def get_sjedala(self):
        return json.loads(self.sjedala)
