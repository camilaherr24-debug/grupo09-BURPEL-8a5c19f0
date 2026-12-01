import pymysql
from werkzeug.security import check_password_hash, generate_password_hash
from api.database.conexion import obtener_conexion
from api.utils.esquemas import cargar_esquema_json
from api.utils.validacion import validar_contra_schema

SCHEMA_REGISTRO = cargar_esquema_json("usuario_registro.schema.json")
SCHEMA_LOGIN = cargar_esquema_json("usuario_login.schema.json")
SCHEMA_CAMBIO_PASSWORD = cargar_esquema_json("cambio_password.schema.json")


def hashear_password(password_plana):
    return generate_password_hash(password_plana)


def verificar_password(password_plana, password_hash):
    return check_password_hash(password_hash, password_plana)


def registrar_usuario(datos):
    datos_validados = validar_contra_schema(datos, SCHEMA_REGISTRO)
    password_hash = hashear_password(datos_validados["password"])

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id FROM usuarios WHERE email = %s",
                (datos_validados["email"],),
            )
            if cur.fetchone():
                raise ValueError("Ya existe un usuario registrado con ese email")

            cur.execute(
                """
                INSERT INTO usuarios (nombre, email, password_hash)
                VALUES (%s, %s, %s)
                """,
                (
                    datos_validados["nombre"],
                    datos_validados["email"],
                    password_hash,
                ),
            )
            nuevo_id = cur.lastrowid
        conn.commit()
    finally:
        conn.close()

    return {
        "mensaje": "Usuario registrado correctamente",
        "usuario": {
            "id": nuevo_id,
            "nombre": datos_validados["nombre"],
            "email": datos_validados["email"],
        },
    }


def iniciar_sesion(datos):
    datos_validados = validar_contra_schema(datos, SCHEMA_LOGIN)

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, nombre, email, password_hash, activo
                FROM usuarios
                WHERE email = %s
                """,
                (datos_validados["email"],),
            )
            usuario = cur.fetchone()
    finally:
        conn.close()

    if not usuario or not verificar_password(
        datos_validados["password"], usuario["password_hash"]
    ):
        raise ValueError("Email o contraseña incorrectos")

    if not usuario["activo"]:
        raise ValueError("El usuario se encuentra inactivo")

    return {
        "mensaje": "Inicio de sesión exitoso",
        "usuario": {
            "id": usuario["id"],
            "nombre": usuario["nombre"],
            "email": usuario["email"],
        },
    }


def cambiar_password(datos, usuario_id=None):
    datos_validados = validar_contra_schema(datos, SCHEMA_CAMBIO_PASSWORD)

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            if usuario_id is not None:
                cur.execute(
                    "SELECT id, password_hash FROM usuarios WHERE id = %s",
                    (usuario_id,),
                )
            elif "email" in datos_validados:
                cur.execute(
                    "SELECT id, password_hash FROM usuarios WHERE email = %s",
                    (datos_validados["email"],),
                )
            else:
                raise ValueError("Falta identificar al usuario para cambiar la contraseña")

            usuario = cur.fetchone()
            if not usuario:
                raise ValueError("Usuario no encontrado")

            if not verificar_password(
                datos_validados["password_actual"], usuario["password_hash"]
            ):
                raise ValueError("La contraseña actual no es correcta")

            nueva_password_hash = hashear_password(datos_validados["password_nueva"])
            cur.execute(
                "UPDATE usuarios SET password_hash = %s WHERE id = %s",
                (nueva_password_hash, usuario["id"]),
            )
        conn.commit()
    finally:
        conn.close()

<<<<<<< HEAD
    nueva_password_hash = hashear_password(datos_validados["password_nueva"])
    # actualizar contraseña del usuario en la base de datos
=======
>>>>>>> 6aefd2a4aa0a408011f345245f3b7bdfe0b9fa0b
    return {
        "mensaje": "Contraseña actualizada correctamente",
    }