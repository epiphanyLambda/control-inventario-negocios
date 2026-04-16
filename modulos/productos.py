import customtkinter as ctk
from tkinter import ttk, messagebox
from db import conectar

def ventana_productos():
    win = ctk.CTkToplevel()
    win.geometry("900x500")
    win.title("Productos")

    nombre = ctk.CTkEntry(win, placeholder_text="Nombre")
    codigo = ctk.CTkEntry(win, placeholder_text="Código")
    precio = ctk.CTkEntry(win, placeholder_text="Precio")
    stock = ctk.CTkEntry(win, placeholder_text="Stock")

    nombre.pack()
    codigo.pack()
    precio.pack()
    stock.pack()

    # PROVEEDORES
    conn = conectar()
    proveedores = conn.execute("SELECT id,nombre FROM proveedores").fetchall()
    conn.close()

    lista_prov = {p[1]: p[0] for p in proveedores}

    proveedor_combo = ttk.Combobox(win, values=list(lista_prov.keys()))
    proveedor_combo.pack()

    # TABLA 
    tree = ttk.Treeview(win, columns=("Nombre","Codigo","Precio","Stock","Proveedor"), show="headings")

    for col in ("Nombre","Codigo","Precio","Stock","Proveedor"):
        tree.heading(col, text=col)

    tree.pack(fill="both", expand=True)

    def cargar():
        for i in tree.get_children():
            tree.delete(i)

        conn = conectar()

        data = conn.execute("""
        SELECT p.nombre, p.codigo, p.precio, p.stock, pr.nombre
        FROM productos p
        LEFT JOIN producto_proveedor pp ON p.id = pp.producto_id
        LEFT JOIN proveedores pr ON pp.proveedor_id = pr.id
        """).fetchall()

        for row in data:
            tree.insert("", "end", values=row)

        conn.close()

    def guardar():
        try:
            float(precio.get())
            int(stock.get())
        except:
            messagebox.showerror("Error","Datos inválidos")
            return

        conn = conectar()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO productos (nombre,codigo,precio,stock) VALUES (?,?,?,?)",
            (nombre.get(),codigo.get(),precio.get(),stock.get())
        )

        producto_id = cur.lastrowid

        if proveedor_combo.get():
            proveedor_id = lista_prov[proveedor_combo.get()]
            cur.execute(
                "INSERT INTO producto_proveedor (producto_id,proveedor_id) VALUES (?,?)",
                (producto_id, proveedor_id)
            )

        conn.commit()
        conn.close()

        win.destroy()

    ctk.CTkButton(win, text="Guardar", command=guardar).pack()

    cargar()