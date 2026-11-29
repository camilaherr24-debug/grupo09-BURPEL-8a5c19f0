from flask import Blueprint, jsonify, request


tecnologias_bp = Blueprint("tecnologias", __name__, url_prefix="/api/tecnologias")

@tecnologias_bp.route("/", methods=["GET"])
def listar():
    return jsonify({"mensaje": "lista de tecnologías"}), 200

# Bloquear todos los demás métodos
@tecnologias_bp.route("/", methods=["POST", "PUT", "DELETE"])
def no_permitido():
    return jsonify({"error": "No se permite modificar el catálogo de tecnologías"}), 405