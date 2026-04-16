import customtkinter as ctk
from db import crear_tablas
from login import login_app
from modulos.dashboard import ventana_dashboard
from modulos.productos import ventana_productos
from modulos.proveedores import ventana_proveedores
from modulos.inventario import ventana_inventario
from modulos.reportes import ventana_reportes

crear_tablas()

def sistema(rol):
    app = ctk.CTk()
    app.geometry("900x600")
    app.title("Sistema de Inventario")

    ctk.CTkLabel(app, text=f"Rol: {rol}", font=("Arial", 16)).pack(pady=10)

    if rol == "admin":
        ctk.CTkButton(app, text="Dashboard", command=ventana_dashboard).pack(pady=5)

    ctk.CTkButton(app, text="Productos", command=ventana_productos).pack(pady=5)
    ctk.CTkButton(app, text="Proveedores", command=ventana_proveedores).pack(pady=5)
    ctk.CTkButton(app, text="Inventario", command=ventana_inventario).pack(pady=5)
    ctk.CTkButton(app, text="Reportes", command=ventana_reportes).pack(pady=5)

    app.mainloop()

login_app(sistema)