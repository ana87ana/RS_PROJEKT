from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base
import json

Base = declarative_base()
class Kino(Base):
    __tablename__ = "kina"

    id = Column(Integer, primary_key=True, index=True)
    naziv = Column(String, index=True)
    id_grad = Column(Integer, index=True)

class Dvorana(Base):
    __tablename__ = "dvorane"

    id = Column(Integer, primary_key=True, index=True)
    kino_id = Column(Integer, index=True)
    naziv = Column(String)
    sjedala = Column(Text) 

    def set_sjedala(self, lista):
        self.sjedala = json.dumps(lista)

    def get_sjedala(self):
        return json.loads(self.sjedala)
class Projekcija(Base):
    __tablename__ = "projekcije"

    id = Column(Integer, primary_key=True, index=True)
    film_id = Column(Integer, index=True)
    kino_id = Column(Integer, index=True)
    dvorana_id = Column(Integer, index=True)
    vrijeme = Column(String)
    zauzeta_sjedala = Column(Text)  # JSON list

    def set_sjedala(self, lista):
        self.zauzeta_sjedala = json.dumps(lista)

    def get_sjedala(self):
        return json.loads(self.zauzeta_sjedala)
