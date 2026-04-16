import customtkinter as ctk
from db import conectar

import matplotlib
matplotlib.use("TkAgg")

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt


def ventana_dashboard():
    win = ctk.CTkToplevel()
    win.geometry("1000x600")
    win.title("Dashboard")

    # DATOS
    conn = conectar()

    total = conn.execute("SELECT COUNT(*) FROM productos").fetchone()[0]
    bajo = conn.execute("SELECT COUNT(*) FROM productos WHERE stock < 5").fetchone()[0]

    ventas = conn.execute("""
    SELECT p.nombre, SUM(m.cantidad)
    FROM movimientos m
    JOIN productos p ON m.producto_id = p.id
    WHERE m.tipo='salida'
    GROUP BY p.nombre
    """).fetchall()

    conn.close()

    # METRICAS
    top_frame = ctk.CTkFrame(win)
    top_frame.pack(fill="x", padx=10, pady=10)

    ctk.CTkLabel(top_frame, text=f"Total Productos: {total}", font=("Arial",18)).pack(side="left", padx=20)
    ctk.CTkLabel(top_frame, text=f"Stock Bajo: {bajo}", text_color="red", font=("Arial",18)).pack(side="left", padx=20)

    # GRAFICA 
    chart_frame = ctk.CTkFrame(win)
    chart_frame.pack(fill="both", expand=True, padx=10, pady=10)

    if ventas:
        nombres = [v[0] for v in ventas]
        cantidades = [v[1] for v in ventas]

        fig, ax = plt.subplots()
        ax.bar(nombres, cantidades)

        ax.set_title("Ventas por Producto")
        ax.set_xlabel("Producto")
        ax.set_ylabel("Cantidad")

        plt.xticks(rotation=30)

        canvas = FigureCanvasTkAgg(fig, master=chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    else:
        ctk.CTkLabel(chart_frame, text="No hay ventas registradas").pack(pady=50)