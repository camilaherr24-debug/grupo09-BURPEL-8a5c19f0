rom sqlalchemy.orm import Session
from api.models.proyecto import Proyecto
from api.schemas.proyecto import ProyectoCreate, ProyectoUpdate
from datetime import datetime

def crear_proyecto(db: Session, datos: ProyectoCreate, usuario_id: int):
    db_proyecto = Proyecto(
        nombre=datos.nombre,
        descripcion=datos.descripcion,
        etapa=datos.etapa,
        fecha_creacion=datetime.now(),
        fecha_actualizacion=datetime.now(),
        usuario_id=usuario_id
    )
    db.add(db_proyecto)
    db.commit()
    db.refresh(db_proyecto)
    return db_proyecto

def obtener_todos(db: Session):
    return db.query(Proyecto).all()

def obtener_por_id(db: Session, proyecto_id: int):
    return db.query(Proyecto).filter(Proyecto.id == proyecto_id).first()

def obtener_proyectos_por_usuario(db: Session, usuario_id: int):
    return db.query(Proyecto).filter(Proyecto.usuario_id == usuario_id).all()

def actualizar_proyecto(db: Session, proyecto_id: int, datos: ProyectoUpdate, usuario_id: int):
    proyecto = obtener_por_id(db, proyecto_id)
    if not proyecto or proyecto.usuario_id != usuario_id:
        return None
    for clave, valor in datos.dict(exclude_unset=True).items():
        setattr(proyecto, clave, valor)
    proyecto.fecha_actualizacion = datetime.now()
    db.commit()
    db.refresh(proyecto)
    return proyecto

def eliminar_proyecto(db: Session, proyecto_id: int, usuario_id: int):
    proyecto = obtener_por_id(db, proyecto_id)
    if not proyecto or proyecto.usuario_id != usuario_id:
        return False
    db.delete(proyecto)
    db.commit()
    return True