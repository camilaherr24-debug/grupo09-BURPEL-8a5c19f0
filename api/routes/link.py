from flask import Blueprint, jsonify, request
from api.database.conexion import obtener_conexion

link_bp = Blueprint("link", __name__)


@link_bp.route("/", methods=["GET"])
def listar_links():
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM links ORDER BY id ASC")
            filas = cur.fetchall()
    finally:
        conn.close()
    return jsonify(filas), 200


@link_bp.route("/", methods=["POST"])
def crear_link():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "El cuerpo de la petición debe ser un JSON válido"}), 400

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO links (proyecto_id, titulo, url)
                VALUES (%s, %s, %s)
                """,
                (
                    payload.get("proyecto_id"),
                    payload.get("titulo"),
                    payload.get("url"),
                ),
            )
            nuevo_id = cur.lastrowid
        conn.commit()
    except Exception as err:
        return jsonify({"error": str(err)}), 400
    finally:
        conn.close()

    return jsonify({"id": nuevo_id, "mensaje": "Link registrado"}), 201