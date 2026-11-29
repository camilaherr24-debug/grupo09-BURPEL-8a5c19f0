from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class ProyectoBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=150)
    descripcion: str = Field(..., max_length=500)
    etapa: str = Field(..., description="idea, planificacion, en_desarrollo, pruebas, finalizado")

class ProyectoCreate(ProyectoBase):
    lenguajes: Optional[List[int]] = []
    tecnologias: Optional[List[int]] = []
    links: Optional[List[str]] = []

class ProyectoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2, max_length=150)
    descripcion: Optional[str] = Field(None, max_length=500)
    etapa: Optional[str] = None
    lenguajes: Optional[List[int]] = None
    tecnologias: Optional[List[int]] = None
    links: Optional[List[str]] = None

class ProyectoResponse(ProyectoBase):
    id: int
    usuario_id: int
    fecha_creacion: Optional[datetime]
    fecha_actualizacion: Optional[datetime]
    lenguajes: Optional[List] = []
    tecnologias: Optional[List] = []
    links: Optional[List[str]] = []

    class Config:
        from_attributes = True