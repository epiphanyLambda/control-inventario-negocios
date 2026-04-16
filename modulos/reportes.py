import customtkinter as ctk
from openpyxl import Workbook
from db import conectar
import os
from datetime import datetime


def ventana_reportes():
    win = ctk.CTkToplevel()
    win.geometry("400x250")
    win.title("Reportes")

    def exportar():
        try:
            # Creacion del excel
            wb = Workbook()
            ws = wb.active
            ws.title = "Inventario"

            ws.append(["Nombre", "Código", "Stock", "Precio"])

            conn = conectar()
            data = conn.execute("SELECT nombre, codigo, stock, precio FROM productos")

            for row in data:
                ws.append(row)

            conn.close()

            # Crear en appdata
            carpeta = os.path.join(os.getenv("LOCALAPPDATA"), "InventarioApp", "reportes")

            if not os.path.exists(carpeta):
                os.makedirs(carpeta)

            # Nombre del archivo
            nombre_archivo = f"reporte_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            ruta_archivo = os.path.join(carpeta, nombre_archivo)

            # Guardar archivo
            wb.save(ruta_archivo)

            # Mensaje al user
            resultado.configure(
                text=f"Reporte generado:\n{ruta_archivo}",
                text_color="green"
            )

        except Exception as e:
            resultado.configure(
                text=f"Error: {str(e)}",
                text_color="red"
            )
        
        os.startfile(ruta_archivo)

    # UI
    ctk.CTkLabel(win, text="Generar Reporte de Inventario", font=("Arial", 16)).pack(pady=20)

    ctk.CTkButton(win, text="Exportar a Excel", command=exportar).pack(pady=10)

    resultado = ctk.CTkLabel(win, text="")
    resultado.pack(pady=10)