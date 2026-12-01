from flask import Flask, render_template
from flask_cors import CORS
from settings import SECRET_KEY
from api.manejadores import registrar_manejadores
<<<<<<< HEAD
from api.routes.auth import auth_bp
from api.routes.catalogo import catalogo_bp
from api.routes.habilidades import habilidades_bp
=======

from api.routes.auth import auth_bp
from api.routes.catalogo import catalogo_bp
from api.routes.habilidades import habilidades_bp
from api.routes.link import link_bp
from api.routes.usuario import usuario_bp
>>>>>>> 6aefd2a4aa0a408011f345245f3b7bdfe0b9fa0b

app = Flask(__name__)
CORS(app)
app.secret_key = SECRET_KEY

<<<<<<< HEAD
# Rutas de páginas HTML
=======

>>>>>>> 6aefd2a4aa0a408011f345245f3b7bdfe0b9fa0b
@app.route("/")
@app.route("/index.html")
def inicio():
    return render_template("index.html")


@app.route("/registro")
@app.route("/registro.html")
def pagina_registro():
    return render_template("registro.html")


@app.route("/login")
@app.route("/login.html")
def pagina_login():
    return render_template("login.html")


@app.route("/tecnologias")
@app.route("/tecnologias.html")
def pagina_tecnologias():
    return render_template("tecnologias.html")


@app.route("/lenguajes")
@app.route("/lenguajes.html")
def pagina_lenguajes():
    return render_template("lenguajes.html")

<<<<<<< HEAD
# Registrar los Blueprints
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(catalogo_bp, url_prefix="/api/catalogo")
app.register_blueprint(habilidades_bp, url_prefix="/api/habilidades")
=======

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(usuario_bp, url_prefix="/api/usuarios")
app.register_blueprint(catalogo_bp, url_prefix="/api/catalogo")
app.register_blueprint(habilidades_bp, url_prefix="/api/habilidades")
app.register_blueprint(link_bp, url_prefix="/api/links")
>>>>>>> 6aefd2a4aa0a408011f345245f3b7bdfe0b9fa0b

registrar_manejadores(app)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)