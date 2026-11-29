from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from api.db import get_db
from api.schemas.lenguaje import Lenguaje
from api.services.lenguaje_service import obtener_lenguajes, obtener_lenguaje_por_id

router = APIRouter(prefix="/lenguajes", tags=["lenguajes"])

#  Solo se permite  (GET)
@router.get("/", response_model=list[Lenguaje])
def listar_lenguajes(db: Session = Depends(get_db)):
    return obtener_lenguajes(db)

@router.get("/{lenguaje_id}", response_model=Lenguaje)
def obtener_lenguaje(lenguaje_id: int, db: Session = Depends(get_db)):
    dato = obtener_lenguaje_por_id(db, lenguaje_id)
    if not dato:
        raise HTTPException(status_code=404, detail="Lenguaje no encontrado")
    return dato

#  Métodos bloqueados — Devuelven 405 Method Not Allowed
@router.post("/", status_code=405)
def crear_lenguaje_no_permitido():
    raise HTTPException(status_code=405, detail="No se permite crear lenguajes. El catálogo es de solo lectura.")

@router.put("/{lenguaje_id}", status_code=405)
def modificar_lenguaje_no_permitido(lenguaje_id: int):
    raise HTTPException(status_code=405, detail="No se permite modificar lenguajes. El catálogo es de solo lectura.")

@router.delete("/{lenguaje_id}", status_code=405)
def eliminar_lenguaje_no_permitido(lenguaje_id: int):
    raise HTTPException(status_code=405, detail="No se permite eliminar lenguajes. El catálogo es de solo lectura.")