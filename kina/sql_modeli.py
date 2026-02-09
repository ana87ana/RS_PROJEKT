from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Kino(Base):
    __tablename__ = "kina"

    id = Column(Integer, primary_key=True, index=True)
    naziv = Column(String, index=True)
    količina_dvorana = Column(Integer)
    id_grad = Column(Integer, index=True)  
