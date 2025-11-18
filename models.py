from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Character(Base):
    __tablename__ = 'characters'

    id = Column(Integer, primary_key=True)
    birth_year = Column(String(50), nullable=True)
    eye_color = Column(String(50), nullable=True)
    gender = Column(String(50), nullable=True)
    hair_color = Column(String(50), nullable=True)
    homeworld = Column(Text, nullable=True)
    mass = Column(String(50), nullable=True)
    name = Column(String(100), nullable=False)
    skin_color = Column(String(50), nullable=True)

    def __repr__(self):
        return f"<Character(id={self.id}, name='{self.name}')>"