from sqlalchemy.orm import Session
from api.models.habilidad_lenguaje import HabilidadLenguaje
from api.utils.api_profesor import verificar_recurso_existe  # ✅ Importante

def agregar_habilidad_lenguaje(db: Session, usuario_id: int, lenguaje_id: int, nivel: int):
    
    
    existe = verificar_recurso_existe("lenguajes", lenguaje_id)
    if not existe:
        return {"error": f"El lenguaje con id {lenguaje_id} no existe en el catálogo"}, 400
    
    
    nueva = HabilidadLenguaje(
        usuario_id=usuario_id,
        lenguaje_id=lenguaje_id,
        nivel=nivel
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva