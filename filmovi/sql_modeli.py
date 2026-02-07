from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base
import json

Base = declarative_base()

class Film(Base):
    __tablename__ = "filmovi"

    id = Column(Integer, primary_key=True, index=True)
    ime = Column(String, index=True)
    vrijeme_trajanja = Column(Integer)
    žanr = Column(String)
    poster = Column(String)
    direktor = Column(String)
    glumci = Column(Text) 
    kratki_sadrzaj = Column(Text)
    dobna_granica = Column(String)

    def set_glumci(self, lista):
        self.glumci = json.dumps(lista)

    def get_glumci(self):
        return json.loads(self.glumci)
