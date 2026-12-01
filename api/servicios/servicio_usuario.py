from api.database.conexion import obtener_conexion
from api.utils.esquemas import cargar_esquema_json
from api.utils.validacion import validar_contra_schema

SCHEMA_ACTUALIZAR_USUARIO = cargar_esquema_json("usuario.schema.json")


def _formatear_usuario(fila):
    return {
        "id": fila["id"],
        "nombre": fila["nombre"],
        "email": fila["email"],
        "activo": bool(fila["activo"]),
        "creado_en": str(fila["creado_en"]) if fila.get("creado_en") else None,
    }


def obtener_perfil_usuario(usuario_id):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, nombre, email, activo, creado_en
                FROM usuarios
                WHERE id = %s
                """,
                (usuario_id,),
            )
            usuario = cur.fetchone()
    finally:
        conn.close()

    if not usuario:
        raise ValueError("Usuario no encontrado")

    return _formatear_usuario(usuario)


def actualizar_perfil_usuario(usuario_id, datos):
    datos_validados = validar_contra_schema(datos, SCHEMA_ACTUALIZAR_USUARIO)

    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, nombre, email, activo, creado_en
                FROM usuarios
                WHERE id = %s
                """,
                (usuario_id,),
            )
            actual = cur.fetchone()
            if not actual:
                raise ValueError("Usuario no encontrado")

            nuevo_nombre = datos_validados.get("nombre", actual["nombre"])
            nuevo_email = datos_validados.get("email", actual["email"])

            if nuevo_email != actual["email"]:
                cur.execute(
                    "SELECT id FROM usuarios WHERE email = %s AND id != %s",
                    (nuevo_email, usuario_id),
                )
                if cur.fetchone():
                    raise ValueError("Ese email ya está en uso por otro usuario")

            cur.execute(
                """
                UPDATE usuarios
                SET nombre = %s, email = %s
                WHERE id = %s
                """,
                (nuevo_nombre, nuevo_email, usuario_id),
            )
        conn.commit()
    finally:
        conn.close()

    return obtener_perfil_usuario(usuario_id)


def listar_usuarios():
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, nombre, email, activo, creado_en
                FROM usuarios
                ORDER BY id ASC
                """
            )
            filas = cur.fetchall()
    finally:
        conn.close()

    return [_formatear_usuario(fila) for fila in filas]