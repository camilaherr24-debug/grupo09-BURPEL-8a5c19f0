import pymysql
from pymysql.cursors import DictCursor
import settings


def obtener_conexion():
    bd = settings.BASE_DATOS
    return pymysql.connect(
        host=bd.get("host", "127.0.0.1"),
        port=int(bd.get("puerto", 3306)),
        user=bd.get("usuario", "root"),
        password=bd.get("clave", ""),
        database=bd.get("nombre_base", "proyecto_informatico"),
        charset="utf8mb4",
        cursorclass=DictCursor,
    )