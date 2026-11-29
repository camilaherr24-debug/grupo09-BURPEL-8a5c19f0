from sqlalchemy.orm import Session
from api.models.habilidad_tecnologia import HabilidadTecnologia
from api.models.usuario import Usuario
from api.models.tecnologia import Tecnologia
from api.utils.api_profesor import verificar_recurso_existe  # ✅ Importante

def agregar_habilidad_tecnologia(db: Session, usuario_id: int, tecnologia_id: int, nivel: int):
    
    existe = verificar_recurso_existe("tecnologias", tecnologia_id)
    if not existe:
        return {"error": f"La tecnología con id {tecnologia_id} no existe en el catálogo"}, 400
    
    #  guardar porque existe la tecnología en el catálogo
    nueva = HabilidadTecnologia(
        usuario_id=usuario_id,
        tecnologia_id=tecnologia_id,
        nivel=nivel
    )
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva