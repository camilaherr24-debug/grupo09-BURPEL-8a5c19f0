from flask import Blueprint, jsonify, request
import requests

catalogo_bp = Blueprint("catalogo", __name__, url_prefix="/api/catalogo")

API_BASE_URL = "https://api-profesor.upso.edu.ar/api/v1"
ACCESS_KEY = "grupo09-BURPEL-8a5c19f0 
HEADERS = {"Grupo-Access-Key": ACCESS_KEY}

@catalogo_bp.route("/tecnologias", methods=["GET"])
def listar_tecnologias():
    resp = requests.get(f"{API_BASE_URL}/tecnologias", headers=HEADERS)
    return jsonify(resp.json()), resp.status_code

@catalogo_bp.route("/lenguajes", methods=["GET"])
def listar_lenguajes():
    resp = requests.get(f"{API_BASE_URL}/lenguajes", headers=HEADERS)
    return jsonify(resp.json()), resp.status_code