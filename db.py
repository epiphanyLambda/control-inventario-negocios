import sqlite3
import os

def obtener_ruta_db():
    carpeta = os.path.join(os.getenv("LOCALAPPDATA"), "InventarioApp")

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    return os.path.join(carpeta, "inventario.db")


def conectar():
    return sqlite3.connect(obtener_ruta_db())

def crear_tablas():
    conn = conectar()
    cur = conn.cursor()

    # USUARIOS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS usuarios(
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE,
        password TEXT,
        rol TEXT
    )
    """)

    # PRODUCTOS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY,
        nombre TEXT,
        codigo TEXT UNIQUE,
        precio REAL,
        stock INTEGER DEFAULT 0
    )
    """)

    # PROVEEDORES
    cur.execute("""
    CREATE TABLE IF NOT EXISTS proveedores(
        id INTEGER PRIMARY KEY,
        nombre TEXT,
        telefono TEXT,
        correo TEXT
    )
    """)

    # RELACIÓN PRODUCTO-PROVEEDOR
    cur.execute("""
    CREATE TABLE IF NOT EXISTS producto_proveedor(
        id INTEGER PRIMARY KEY,
        producto_id INTEGER,
        proveedor_id INTEGER
    )
    """)

    # MOVIMIENTOS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS movimientos(
        id INTEGER PRIMARY KEY,
        producto_id INTEGER,
        tipo TEXT,
        cantidad INTEGER,
        fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()