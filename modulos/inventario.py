import customtkinter as ctk
from tkinter import ttk, messagebox
from db import conectar
from utils import backup

def ventana_inventario():
    win = ctk.CTkToplevel()
    win.geometry("400x300")

    conn = conectar()
    productos = conn.execute("SELECT id,nombre,precio FROM productos").fetchall()
    conn.close()

    lista = {f"{p[1]} (${p[2]})": (p[0], p[2]) for p in productos}

    combo = ttk.Combobox(win, values=list(lista.keys()))
    combo.pack()

    tipo = ttk.Combobox(win, values=["entrada","salida"])
    tipo.pack()

    cantidad = ctk.CTkEntry(win)
    cantidad.pack()

    total_label = ctk.CTkLabel(win, text="Total: $0")
    total_label.pack()

    def calcular_total(event=None):
        if combo.get() and cantidad.get():
            precio = lista[combo.get()][1]
            total = precio * int(cantidad.get())
            total_label.configure(text=f"Total: ${total}")

    cantidad.bind("<KeyRelease>", calcular_total)
    combo.bind("<<ComboboxSelected>>", calcular_total)

    def registrar():
        pid = lista.get(combo.get())[0]
        cant = int(cantidad.get())

        conn = conectar()
        cur = conn.cursor()

        stock = cur.execute("SELECT stock FROM productos WHERE id=?", (pid,)).fetchone()[0]

        if tipo.get() == "salida" and cant > stock:
            messagebox.showerror("Error","Stock insuficiente")
            return

        nuevo = stock + cant if tipo.get()=="entrada" else stock - cant

        cur.execute("UPDATE productos SET stock=? WHERE id=?", (nuevo,pid))
        cur.execute("INSERT INTO movimientos (producto_id,tipo,cantidad) VALUES (?,?,?)",
                    (pid,tipo.get(),cant))

        conn.commit()
        conn.close()

        backup()
        win.destroy()

    ctk.CTkButton(win, text="Registrar", command=registrar).pack()