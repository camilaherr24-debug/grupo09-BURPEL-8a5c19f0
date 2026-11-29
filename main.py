from flask import Flask, render_template
from flask_cors import CORS
from settings import SECRET_KEY
from api.manejadores import registrar_manejadores


# Importar todos los Blueprints
from api.routes.auth import bp as auth_bp
from api.routes.usuario import bp as usuario_bp
from api.routes.tecnologias import tecnologias_bp
from api.routes.lenguajes import router as lenguajes_bp
from api.routes.habilidades_tecnologia import bp as habilidades_tecnologia_bp
from api.routes.habilidades_lenguaje import bp as habilidades_lenguaje_bp
from api.routes.proyecto import bp as proyecto_bp
from api.routes.perfil import perfil_bp
from api.routes.link import bp as link_bp
from api.routes.catalogo import bp as catalogo_bp

app = Flask(__name__)
CORS(app)
app.secret_key = SECRET_KEY

# Rutas de páginas HTML (Cliente Web)
@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/registro")
def pagina_registro():
    return render_template("registro.html")

@app.route("/login")
def pagina_login():
    return render_template("login.html")

@app.route("/tecnologias")
def pagina_tecnologias():
    return render_template("tecnologias.html")

@app.route("/lenguajes")
def pagina_lenguajes():
    return render_template("lenguajes.html")

#Registrar rutas de la API
app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(usuario_bp, url_prefix="/api/usuarios")
app.register_blueprint(tecnologias_bp, url_prefix="/api/tecnologias")
app.register_blueprint(lenguajes_bp, url_prefix="/api/lenguajes")
app.register_blueprint(habilidades_tecnologia_bp, url_prefix="/api/habilidades-tecnologias")
app.register_blueprint(habilidades_lenguaje_bp, url_prefix="/api/habilidades-lenguajes")
app.register_blueprint(proyecto_bp, url_prefix="/api/proyectos")
app.register_blueprint(perfil_bp, url_prefix="/api/perfil")
app.register_blueprint(link_bp, url_prefix="/api/links")
app.register_blueprint(catalogo_bp, url_prefix="/api/catalogo")
app.register_blueprint(proyecto_bp, url_prefix="/api/proyectos")


registrar_manejadores(app)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)