import customtkinter as ctk
from db import conectar

def login_app(abrir_sistema):

    def verificar_admin():
        conn = conectar()
        cur = conn.cursor()
        cur.execute("SELECT * FROM usuarios WHERE rol='admin'")
        admin = cur.fetchone()
        conn.close()
        return admin

    def crear_admin():
        conn = conectar()
        conn.execute(
            "INSERT INTO usuarios (username,password,rol) VALUES (?,?,?)",
            (user.get(), password.get(), "admin")
        )
        conn.commit()
        conn.close()
        app.destroy()
        abrir_sistema("admin")

    def validar():
        conn = conectar()
        cur = conn.cursor()
        cur.execute("SELECT * FROM usuarios WHERE username=? AND password=?",
                    (user.get(), password.get()))
        data = cur.fetchone()
        conn.close()

        if data:
            app.destroy()
            abrir_sistema(data[3])
        else:
            error.configure(text="Credenciales incorrectas")

    app = ctk.CTk()
    app.geometry("400x300")

    user = ctk.CTkEntry(app, placeholder_text="Usuario")
    password = ctk.CTkEntry(app, placeholder_text="Contraseña", show="*")
    error = ctk.CTkLabel(app, text="", text_color="red")

    user.pack(pady=10)
    password.pack(pady=10)
    error.pack()

    if not verificar_admin():
        ctk.CTkLabel(app, text="Crear usuario ADMIN").pack()
        ctk.CTkButton(app, text="Crear", command=crear_admin).pack()
    else:
        ctk.CTkButton(app, text="Login", command=validar).pack()

    app.mainloop()