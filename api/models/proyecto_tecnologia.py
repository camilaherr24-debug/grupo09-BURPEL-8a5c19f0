from sqlalchemy import Column, Integer, ForeignKey
from api.models.base import Base

class ProyectoTecnologia(Base):
    __tablename__ = "proyecto_tecnologia"
    
    proyecto_id = Column(Integer, ForeignKey("proyectos.id"), primary_key=True)
    tecnologia_id = Column(Integer, ForeignKey("tecnologias.id"), primary_key=True)