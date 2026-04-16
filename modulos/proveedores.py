import customtkinter as ctk
from db import conectar

def ventana_proveedores():
    win = ctk.CTkToplevel()
    win.geometry("500x400")

    nombre = ctk.CTkEntry(win, placeholder_text="Nombre")
    telefono = ctk.CTkEntry(win, placeholder_text="Teléfono")
    correo = ctk.CTkEntry(win, placeholder_text="Correo")

    nombre.pack()
    telefono.pack()
    correo.pack()

    def guardar():
        conn = conectar()
        conn.execute("INSERT INTO proveedores (nombre,telefono,correo) VALUES (?,?,?)",
                     (nombre.get(),telefono.get(),correo.get()))
        conn.commit()
        conn.close()
        win.destroy()

    ctk.CTkButton(win, text="Guardar", command=guardar).pack()