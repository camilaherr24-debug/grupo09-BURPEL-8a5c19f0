from flask import Blueprint, jsonify, request
from api.database.conexion import obtener_conexion

catalogo_bp = Blueprint("catalogo", __name__)


@catalogo_bp.route("/tecnologias", methods=["GET"])
def listar_tecnologias():
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM tecnologias ORDER BY id ASC")
            filas = cur.fetchall()
    finally:
        conn.close()
    return jsonify(filas), 200


@catalogo_bp.route("/tecnologias", methods=["POST"])
def crear_tecnologia():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or not payload.get("nombre"):
        return jsonify({"error": "Debés enviar un JSON con el campo 'nombre'"}), 400

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO tecnologias (nombre) VALUES (%s)",
                (payload["nombre"].strip(),),
            )
            nuevo_id = cur.lastrowid
        conn.commit()
    finally:
        conn.close()

    return jsonify({"id": nuevo_id, "nombre": payload["nombre"].strip()}), 201


@catalogo_bp.route("/lenguajes", methods=["GET"])
def listar_lenguajes():
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM lenguajes ORDER BY id ASC")
            filas = cur.fetchall()
    finally:
        conn.close()
    return jsonify(filas), 200


@catalogo_bp.route("/lenguajes", methods=["POST"])
def crear_lenguaje():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or not payload.get("nombre"):
        return jsonify({"error": "Debés enviar un JSON con el campo 'nombre'"}), 400

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO lenguajes (nombre) VALUES (%s)",
                (payload["nombre"].strip(),),
            )
            nuevo_id = cur.lastrowid
        conn.commit()
    finally:
        conn.close()

    return jsonify({"id": nuevo_id, "nombre": payload["nombre"].strip()}), 201