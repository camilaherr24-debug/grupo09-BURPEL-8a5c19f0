from flask import Blueprint, jsonify, request

habilidades_bp = Blueprint("habilidades", __name__, url_prefix="/api/habilidades")

# Por ahora dejá la estructura lista, agregás los endpoints después
@habilidades_bp.route("/", methods=["GET"])
def listar_habilidades():
    return jsonify({"mensaje": "Endpoint de habilidades — en construcción"}), 200