import shutil
import os
from datetime import datetime
from db import obtener_ruta_db

def backup():
    carpeta = os.path.join(os.getenv("LOCALAPPDATA"), "InventarioApp", "backups")

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    destino = os.path.join(carpeta, f"backup_{datetime.now().strftime('%Y%m%d_%H%M')}.db")

    shutil.copy(obtener_ruta_db(), destino)