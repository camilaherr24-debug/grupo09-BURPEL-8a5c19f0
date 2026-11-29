from flask import Blueprint, jsonify, request
from api.db import get_db
from api.schemas.proyecto import ProyectoCreate, ProyectoUpdate
from api.services.proyecto_service import (
    crear_proyecto, obtener_todos, obtener_por_id,
    actualizar_proyecto, eliminar_proyecto
)
from api.utils.auth import requiere_autenticacion, obtener_usuario_del_token

bp = Blueprint("proyectos", __name__, url_prefix="/api/proyectos")

# Crear proyecto (usuario autenticado)
@bp.route("/", methods=["POST"])
@requiere_autenticacion
def crear():
    usuario_actual = obtener_usuario_del_token()
    datos = request.get_json()
    db = next(get_db())
    proyecto = crear_proyecto(db, ProyectoCreate(**datos), usuario_actual.id)
    return jsonify({
        "id": proyecto.id,
        "mensaje": "Proyecto creado correctamente"
    }), 201

# Ver mis proyectos
@bp.route("/", methods=["GET"])
@requiere_autenticacion
def listar_mios():
    usuario_actual = obtener_usuario_del_token()
    db = next(get_db())
    proyectos = obtener_todos(db)
    # Filtrar solo los del usuario actual
    mis_proyectos = [p for p in proyectos if p.usuario_id == usuario_actual.id]
    return jsonify([{
        "id": p.id,
        "nombre": p.nombre,
        "descripcion": p.descripcion,
        "etapa": p.etapa,
        "fecha_creacion": p.fecha_creacion.isoformat() if p.fecha_creacion else None
    } for p in mis_proyectos]), 200

# Ver un proyecto en particular
@bp.route("/<int:proyecto_id>", methods=["GET"])
@requiere_autenticacion
def ver(proyecto_id):
    usuario_actual = obtener_usuario_del_token()
    db = next(get_db())
    proyecto = obtener_por_id(db, proyecto_id)
    if not proyecto:
        return jsonify({"error": "Proyecto no encontrado"}), 404
    if proyecto.usuario_id != usuario_actual.id:
        return jsonify({"error": "No tenés permiso para ver este proyecto"}), 403
    return jsonify({
        "id": proyecto.id,
        "nombre": proyecto.nombre,
        "descripcion": proyecto.descripcion,
        "etapa": proyecto.etapa,
        "fecha_creacion": proyecto.fecha_creacion.isoformat() if proyecto.fecha_creacion else None,
        "fecha_actualizacion": proyecto.fecha_actualizacion.isoformat() if proyecto.fecha_actualizacion else None
    }), 200

# Editar proyecto — solo el dueño
@bp.route("/<int:proyecto_id>", methods=["PUT"])
@requiere_autenticacion
def actualizar(proyecto_id):
    usuario_actual = obtener_usuario_del_token()
    datos = request.get_json()
    db = next(get_db())
    proyecto = actualizar_proyecto(db, proyecto_id, ProyectoUpdate(**datos), usuario_actual.id)
    if not proyecto:
        return jsonify({"error": "Proyecto no encontrado o no es tuyo"}), 404
    return jsonify({"mensaje": "Proyecto actualizado correctamente"}), 200

# Eliminar proyecto — solo el dueño
@bp.route("/<int:proyecto_id>", methods=["DELETE"])
@requiere_autenticacion
def eliminar(proyecto_id):
    usuario_actual = obtener_usuario_del_token()
    db = next(get_db())
    eliminado = eliminar_proyecto(db, proyecto_id, usuario_actual.id)
    if not eliminado:
        return jsonify({"error": "Proyecto no encontrado o no es tuyo"}), 404
    return jsonify({"mensaje": "Proyecto eliminado correctamente"}), 200