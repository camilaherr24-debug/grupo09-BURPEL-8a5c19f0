from flask import Blueprint, jsonify, request
<<<<<<< HEAD

habilidades_bp = Blueprint("habilidades", __name__, url_prefix="/api/habilidades")

# Por ahora dejá la estructura lista, agregás los endpoints después
@habilidades_bp.route("/", methods=["GET"])
def listar_habilidades():
    return jsonify({"mensaje": "Endpoint de habilidades — en construcción"}), 200
=======
from api.database.conexion import obtener_conexion

habilidades_bp = Blueprint("habilidades", __name__)


@habilidades_bp.route("/tecnologias", methods=["GET"])
def listar_habilidades_tecnologias():
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM habilidades_tecnologias ORDER BY id ASC")
            filas = cur.fetchall()
    finally:
        conn.close()
    return jsonify(filas), 200


@habilidades_bp.route("/tecnologias", methods=["POST"])
def crear_habilidad_tecnologia():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "El cuerpo de la petición debe ser un JSON válido"}), 400

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO habilidades_tecnologias (usuario_id, tecnologia_id, nivel)
                VALUES (%s, %s, %s)
                """,
                (
                    payload.get("usuario_id"),
                    payload.get("tecnologia_id"),
                    payload.get("nivel"),
                ),
            )
            nuevo_id = cur.lastrowid
        conn.commit()
    except Exception as err:
        return jsonify({"error": str(err)}), 400
    finally:
        conn.close()

    return jsonify({"id": nuevo_id, "mensaje": "Habilidad de tecnología registrada"}), 201


@habilidades_bp.route("/lenguajes", methods=["GET"])
def listar_habilidades_lenguajes():
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM habilidades_lenguajes ORDER BY id ASC")
            filas = cur.fetchall()
    finally:
        conn.close()
    return jsonify(filas), 200


@habilidades_bp.route("/lenguajes", methods=["POST"])
def crear_habilidad_lenguaje():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "El cuerpo de la petición debe ser un JSON válido"}), 400

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO habilidades_lenguajes (usuario_id, lenguaje_id, nivel)
                VALUES (%s, %s, %s)
                """,
                (
                    payload.get("usuario_id"),
                    payload.get("lenguaje_id"),
                    payload.get("nivel"),
                ),
            )
            nuevo_id = cur.lastrowid
        conn.commit()
    except Exception as err:
        return jsonify({"error": str(err)}), 400
    finally:
        conn.close()

    return jsonify({"id": nuevo_id, "mensaje": "Habilidad de lenguaje registrada"}), 201
>>>>>>> 6aefd2a4aa0a408011f345245f3b7bdfe0b9fa0b
