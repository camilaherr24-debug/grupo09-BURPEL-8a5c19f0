from flask import Blueprint, jsonify, request
from api.db import get_db
from api.schemas.usuario import UsuarioCreate, UsuarioResponse
from api.services.servicio_usuario import (
    crear_usuario, obtener_todos, obtener_por_id, actualizar_usuario, eliminar_usuario
)
from api.services.habilidad_tecnologia_service import obtener_habilidades_tecnologia_usuario
from api.services.habilidad_lenguaje_service import obtener_habilidades_lenguaje_usuario
from api.services.proyecto_service import obtener_proyectos_por_usuario
from api.utils.auth import requiere_autenticacion, obtener_usuario_del_token

bp = Blueprint("usuarios", __name__, url_prefix="/api/usuarios")

# Crear usuario (registro público)
@bp.route("/", methods=["POST"])
def registrar_usuario():
    datos = request.get_json()
    db = next(get_db())
    usuario = crear_usuario(db, datos)
    return jsonify({
        "id": usuario.id,
        "nombre": usuario.nombre,
        "email": usuario.email
    }), 201

# Listar todos los usuarios
@bp.route("/", methods=["GET"])
@requiere_autenticacion
def listar_usuarios():
    db = next(get_db())
    usuarios = obtener_todos(db)
    return jsonify([{
        "id": u.id,
        "nombre": u.nombre,
        "email": u.email
    } for u in usuarios]), 200

# Obtener mis propios datos (usuario autenticado)
@bp.route("/mi-perfil", methods=["GET"])
@requiere_autenticacion
def mi_perfil():
    usuario_actual = obtener_usuario_del_token()
    db = next(get_db())
    usuario = obtener_por_id(db, usuario_actual.id)
    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify({
        "id": usuario.id,
        "nombre": usuario.nombre,
        "email": usuario.email
    }), 200

# Vista PÚBLICA del portafolio — SIN LOGIN
@bp.route("/<int:usuario_id>/portafolio", methods=["GET"])
def ver_portafolio(usuario_id):
    db = next(get_db())
    
    # Datos básicos del usuario
    usuario = obtener_por_id(db, usuario_id)
    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404
    
    # Obtener sus habilidades
    habilidades_tec = obtener_habilidades_tecnologia_usuario(db, usuario_id)
    habilidades_len = obtener_habilidades_lenguaje_usuario(db, usuario_id)
    
    # Obtener sus proyectos
    proyectos = obtener_proyectos_por_usuario(db, usuario_id)
    
    return jsonify({
        "usuario": {
            "id": usuario.id,
            "nombre": usuario.nombre
        },
        "habilidades_tecnologias": [
            {
                "id": h.id,
                "tecnologia_id": h.tecnologia_id,
                "nivel": h.nivel
            } for h in habilidades_tec
        ],
        "habilidades_lenguajes": [
            {
                "id": h.id,
                "lenguaje_id": h.lenguaje_id,
                "nivel": h.nivel
            } for h in habilidades_len
        ],
        "proyectos": [
            {
                "id": p.id,
                "nombre": p.nombre,
                "descripcion": p.descripcion,
                "etapa": p.etapa,
                "fecha_creacion": p.fecha_creacion.isoformat() if p.fecha_creacion else None,
                "fecha_actualizacion": p.fecha_actualizacion.isoformat() if p.fecha_actualizacion else None
            } for p in proyectos
        ]
    }), 200

# Actualizar mis propios datos
@bp.route("/", methods=["PUT"])
@requiere_autenticacion
def actualizar_mi_perfil():
    usuario_actual = obtener_usuario_del_token()
    datos = request.get_json()
    db = next(get_db())
    usuario = actualizar_usuario(db, usuario_actual.id, datos)
    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify({"mensaje": "Perfil actualizado correctamente"}), 200

# Eliminar mi propia cuenta
@bp.route("/", methods=["DELETE"])
@requiere_autenticacion
def eliminar_mi_cuenta():
    usuario_actual = obtener_usuario_del_token()
    db = next(get_db())
    eliminado = eliminar_usuario(db, usuario_actual.id)
    if not eliminado:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify({"mensaje": "Cuenta eliminada correctamente"}), 200