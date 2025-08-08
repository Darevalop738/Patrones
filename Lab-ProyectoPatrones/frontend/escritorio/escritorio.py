import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import requests
from datetime import datetime

# --- CONFIGURACIÓN ---
API_BASE = "http://localhost:8000"
usuario_actual = None

# --- CLASE PRINCIPAL DE LA APLICACIÓN ---
class SistemaGestionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🏪 Sistema de Gestión Integral")
        self.root.geometry("1200x800")
        
        self.crear_widgets_login()
        self.crear_widgets_app()
        
        self.mostrar_login()

    def crear_widgets_login(self):
        self.login_frame = ttk.Frame(self.root)
        ttk.Label(self.login_frame, text="Iniciar Sesión", font=("Arial", 18, "bold")).pack(pady=20)
        
        form_frame = ttk.Frame(self.login_frame)
        form_frame.pack(pady=20)
        
        ttk.Label(form_frame, text="Email:").grid(row=0, column=0, padx=5, pady=5)
        self.email_entry = ttk.Entry(form_frame, width=30)
        self.email_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Contraseña:").grid(row=1, column=0, padx=5, pady=5)
        self.password_entry = ttk.Entry(form_frame, width=30, show="*")
        self.password_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Button(form_frame, text="Iniciar Sesión", command=self.login).grid(row=2, column=0, columnspan=2, pady=20)
        ttk.Button(form_frame, text="Registrarse", command=self.dialogo_registro).grid(row=3, column=0, columnspan=2)

    def crear_widgets_app(self):
        self.app_frame = ttk.Frame(self.root)
        
        self.crear_menu()
        self.notebook = ttk.Notebook(self.app_frame)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.crear_pestanas()

    def crear_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        usuario_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Usuario", menu=usuario_menu)
        usuario_menu.add_command(label="Mi Perfil", command=self.ver_mi_perfil)
        usuario_menu.add_command(label="Cerrar Sesión", command=self.logout)

    def crear_pestanas(self):
        self.tabs = {}
        tab_configs = {
            "Comentarios": self.crear_pestana_generica,
            "Productos": self.crear_pestana_generica,
            "Usuarios": self.crear_pestana_generica,
            "Administración": self.crear_pestana_administracion,
            "Reventa": self.crear_pestana_reventa
        }
        for nombre, constructor in tab_configs.items():
            self.tabs[nombre] = constructor(nombre)

    def crear_pestana_generica(self, nombre):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=nombre, state="disabled")
        
        ttk.Button(tab, text=f"Actualizar {nombre}", command=lambda n=nombre: self.recargar_datos(n)).pack(pady=10)
        
        columns = self.obtener_columnas_para_modulo(nombre)
        tree = ttk.Treeview(tab, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        tree.pack(fill="both", expand=True, padx=10, pady=10)
        setattr(self, f"tree_{nombre.lower()}", tree)
        return tab

    def crear_pestana_administracion(self, nombre):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=nombre, state="disabled")

        # --- Dashboard ---
        dashboard_frame = ttk.LabelFrame(tab, text="Dashboard")
        dashboard_frame.pack(fill="x", padx=10, pady=10)
        self.dashboard_label = ttk.Label(dashboard_frame, text="Presione 'Actualizar' para cargar...")
        self.dashboard_label.pack(pady=10)
        ttk.Button(dashboard_frame, text="Actualizar Dashboard", command=self.ver_dashboard_admin).pack(pady=5)
        
        # --- Gestión de Usuarios ---
        users_frame = ttk.LabelFrame(tab, text="Gestión de Usuarios")
        users_frame.pack(fill="both", expand=True, padx=10, pady=10)

        action_frame = ttk.Frame(users_frame)
        action_frame.pack(pady=10)

        ttk.Button(action_frame, text="Recargar Lista", command=lambda: self.recargar_datos("Usuarios (Admin)")).pack(side="left", padx=5)
        ttk.Button(action_frame, text="Editar Usuario", command=self.dialogo_editar_usuario_admin).pack(side="left", padx=5)
        ttk.Button(action_frame, text="Eliminar Usuario", command=self.eliminar_usuario_admin).pack(side="left", padx=5)

        columns = self.obtener_columnas_para_modulo("Usuarios (Admin)")
        tree = ttk.Treeview(users_frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
        tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree_usuarios_admin = tree
        return tab

    def crear_pestana_reventa(self, nombre):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text=nombre, state="disabled")
        ttk.Label(tab, text="Módulo de Reventa (en desarrollo)").pack(pady=20)
        return tab

    # --- Lógica de Visibilidad y Autenticación ---
    
    def mostrar_login(self):
        self.app_frame.pack_forget()
        self.login_frame.pack(fill="both", expand=True)
        self.root.config(menu="")

    def mostrar_app(self):
        self.login_frame.pack_forget()
        self.app_frame.pack(fill="both", expand=True)
        self.root.config(menu=self.root.winfo_children()[0]) # Reactivar menú
        self.actualizar_pestanas_segun_rol()
        self.recargar_todos_los_datos()
    
    def login(self):
        global usuario_actual
        email, password = self.email_entry.get(), self.password_entry.get()
        if not email or not password:
            messagebox.showwarning("Entrada inválida", "Email y contraseña son requeridos.")
            return
        try:
            response = requests.post(f"{API_BASE}/usuarios/login", json={"email": email, "password": password})
            if response.status_code == 200:
                usuario_actual = response.json()['usuario']
                self.mostrar_app()
            else:
                messagebox.showerror("Error de Login", response.json().get('detail', 'Credenciales inválidas'))
        except requests.exceptions.ConnectionError as e:
            messagebox.showerror("Error de Conexión", f"No se pudo conectar al servidor: {e}")
    
    def logout(self):
        global usuario_actual
        usuario_actual = None
        self.mostrar_login()

    def actualizar_pestanas_segun_rol(self):
        rol = usuario_actual['rol'].upper()
        permisos = {
            'ADMIN': ["Comentarios", "Productos", "Usuarios", "Administración", "Reventa"],
            'REVENDEDOR': ["Comentarios", "Productos", "Usuarios", "Reventa"],
            'VENDEDOR': ["Comentarios", "Productos", "Usuarios"],
            'COMPRADOR': ["Comentarios", "Productos", "Usuarios"],
            'DONADOR': ["Comentarios", "Productos", "Usuarios"],
        }
        
        for nombre_tab, tab in self.tabs.items():
            if nombre_tab in permisos.get(rol, []):
                self.notebook.tab(tab, state="normal")
            else:
                self.notebook.tab(tab, state="disabled")

    # --- Carga de Datos ---
    
    def recargar_todos_los_datos(self):
        self.recargar_datos("Comentarios")
        self.recargar_datos("Productos")
        self.recargar_datos("Usuarios")

    def recargar_datos(self, modulo):
        endpoints = {
            "Comentarios": "/comentarios/",
            "Productos": "/productos/",
            "Usuarios": "/usuarios/",
            "Usuarios (Admin)": "/admin/usuarios/",
        }
        endpoint = endpoints.get(modulo)
        if not endpoint: return

        tree = getattr(self, f"tree_{modulo.lower().replace(' (admin)','_admin')}", None)
        if not tree: return
            
        for item in tree.get_children():
            tree.delete(item)

        try:
            response = requests.get(f"{API_BASE}{endpoint}")
            if response.status_code == 200:
                clave_json = modulo.lower().replace(' (admin)','')
                items = response.json().get(clave_json, [])
                for item in items:
                    valores = self.formatear_fila_para_modulo(modulo, item)
                    tree.insert("", "end", values=valores)
        except requests.exceptions.ConnectionError as e:
            messagebox.showerror("Error de Conexión", f"No se pudo cargar {modulo}: {e}")

    # --- Formateo y Columnas ---

    def obtener_columnas_para_modulo(self, modulo):
        return {
            "Comentarios": ("ID", "Email", "Texto", "Calificación", "Fecha"),
            "Productos": ("ID", "Nombre", "Precio", "Categoría", "Descripción"),
            "Usuarios": ("Email", "Nombre", "Rol", "Estado", "Fecha Registro"),
            "Usuarios (Admin)": ("ID", "Email", "Nombre", "Rol"),
        }.get(modulo, ())

    def formatear_fila_para_modulo(self, modulo, item):
        try:
            if modulo == "Comentarios":
                return (item["id"], item["usuario_email"], item["texto"], item["calificacion"], item["fecha"])
            if modulo == "Productos":
                return (item["id"], item["nombre"], item["precio"], item["categoria"], item["descripcion"])
            if modulo == "Usuarios":
                return (item["email"], item["nombre"], item["rol"], item.get("estado") or item.get("activo"), item["fecha_registro"])
            if modulo == "Usuarios (Admin)":
                return (item.get("id", "N/A"), item["email"], item["nombre"], item["rol"])
        except KeyError as e:
            print(f"Falta la clave {e} en el item para {modulo}")
            return ()
        return ()

    # --- Diálogos y Acciones ---

    def dialogo_registro(self):
        # ... (implementación del diálogo de registro, similar a la versión anterior pero más limpia)
        pass # Placeholder

    def ver_mi_perfil(self):
        # ... (implementación del diálogo de perfil)
        pass # Placeholder

    def ver_dashboard_admin(self):
        try:
            response = requests.get(f"{API_BASE}/admin/dashboard/")
            if response.status_code == 200:
                resumen = response.json().get('resumen', {})
                info = "\n".join([f"{k.replace('_',' ').capitalize()}: {v}" for k, v in resumen.items()])
                messagebox.showinfo("Dashboard", info)
            else:
                messagebox.showerror("Error", "No se pudo cargar el dashboard.")
        except Exception as e:
            messagebox.showerror("Error de Conexión", str(e))

    def dialogo_editar_usuario_admin(self):
        seleccionado = self.tree_usuarios_admin.focus()
        if not seleccionado:
            messagebox.showwarning("Seleccionar", "Por favor, seleccione un usuario de la lista.")
            return
        
        valores = self.tree_usuarios_admin.item(seleccionado, "values")
        user_id, email, nombre, rol_actual, estado_actual = valores

        dialogo = tk.Toplevel(self.root)
        dialogo.title(f"Editando a {nombre}")
        dialogo.geometry("350x250")

        ttk.Label(dialogo, text=f"Editando Usuario: {nombre} ({email})").pack(pady=10)

        ttk.Label(dialogo, text="Nuevo Rol:").pack()
        rol_var = tk.StringVar(value=rol_actual)
        rol_combo = ttk.Combobox(dialogo, textvariable=rol_var, values=["COMPRADOR", "VENDEDOR", "REVENDEDOR", "DONADOR", "ADMIN"], state="readonly")
        rol_combo.pack(pady=5)

        ttk.Label(dialogo, text="Nuevo Estado:").pack()
        estado_var = tk.StringVar(value=estado_actual)
        estado_combo = ttk.Combobox(dialogo, textvariable=estado_var, values=["activo", "inactivo", "suspendido"], state="readonly")
        estado_combo.pack(pady=5)
        
        def guardar():
            data = {"rol": rol_var.get(), "estado": estado_var.get(), "email": email, "nombre": nombre} # Incluir email y nombre
            try:
                response = requests.put(f"{API_BASE}/admin/usuarios/{user_id}", json=data)
                if response.status_code == 200:
                    messagebox.showinfo("Éxito", "Usuario actualizado correctamente.")
                    dialogo.destroy()
                    self.recargar_datos("Usuarios (Admin)")
                else:
                    messagebox.showerror("Error", response.json().get('detail', 'No se pudo actualizar el usuario.'))
            except Exception as e:
                messagebox.showerror("Error de Conexión", str(e))

        ttk.Button(dialogo, text="Guardar Cambios", command=guardar).pack(pady=20)

    def eliminar_usuario_admin(self):
        seleccionado = self.tree_usuarios_admin.focus()
        if not seleccionado:
            messagebox.showwarning("Seleccionar", "Por favor, seleccione un usuario de la lista.")
            return
        
        user_id = self.tree_usuarios_admin.item(seleccionado, "values")[0]
        if messagebox.askyesno("Confirmar Eliminación", f"¿Está seguro de que desea eliminar al usuario con ID {user_id}?"):
            try:
                response = requests.delete(f"{API_BASE}/admin/usuarios/{user_id}")
                if response.status_code == 200:
                    messagebox.showinfo("Éxito", "Usuario eliminado correctamente.")
                    self.recargar_datos("Usuarios (Admin)")
                else:
                    messagebox.showerror("Error", response.json().get('detail', 'No se pudo eliminar el usuario.'))
            except Exception as e:
                messagebox.showerror("Error de Conexión", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaGestionApp(root)
    root.mainloop()
