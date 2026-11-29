from sqlalchemy import Column, Integer, ForeignKey
from api.models.base import Base

class ProyectoLenguaje(Base):
    __tablename__ = "proyecto_lenguaje"
    
    proyecto_id = Column(Integer, ForeignKey("proyectos.id"), primary_key=True)
    lenguaje_id = Column(Integer, ForeignKey("lenguajes.id"), primary_key=True)