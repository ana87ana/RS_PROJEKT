from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Grad(Base):
    __tablename__ = "gradovi"

    id = Column(Integer, primary_key=True, index=True)
    naziv = Column(String, unique=True, index=True)
