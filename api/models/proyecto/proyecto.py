from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from api.models.base import ModeloBase
from datetime import datetime

class Proyecto(ModeloBase):
    __tablename__ = "proyectos"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False)
    descripcion = Column(String(500), nullable=False)
    etapa = Column(String(50), nullable=False)
    
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    
    fecha_creacion = Column(DateTime, default=datetime.now)
    fecha_actualizacion = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relaciones
    lenguajes = relationship("Lenguaje", secondary="proyecto_lenguaje", back_populates="proyectos")
    tecnologias = relationship("Tecnologia", secondary="proyecto_tecnologia", back_populates="proyectos")
    usuario = relationship("Usuario", back_populates="proyectos")
    links = relationship("Link", back_populates="proyecto", cascade="all, delete-orphan")