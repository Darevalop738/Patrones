import requests
import json
from datetime import datetime

# Configuración de la API
API_BASE = "http://localhost:8000"

# Usuario actual logueado
usuario_actual = None

def menu_principal():
    print("\n" + "="*50)
    print("🏪 SISTEMA DE GESTIÓN INTEGRAL")
    print("="*50)
    if usuario_actual:
        print(f"👤 Usuario: {usuario_actual['nombre']} ({usuario_actual['rol']})")
        print("-"*50)
        print("1. Gestionar Comentarios")
        print("2. Gestionar Productos")
        print("3. Mi Perfil")
        if usuario_actual['rol'].upper() == 'ADMIN':
            print("4. Panel de Administración")
        if usuario_actual['rol'].upper() in ['REVENDEDOR', 'ADMIN']:
            print("5. Sistema de Reventa")
        print("6. Cerrar Sesión")
        print("7. Salir")
    else:
        print("1. Iniciar Sesión")
        print("2. Registrarse")
        print("3. Salir")

def login():
    global usuario_actual
    print("\n🔐 INICIAR SESIÓN")
    email = input("Email: ")
    password = input("Contraseña: ")
    try:
        response = requests.post(f"{API_BASE}/usuarios/login", json={"email": email, "password": password})
        if response.status_code == 200:
            usuario_actual = response.json()['usuario']
            print(f"✅ Bienvenido, {usuario_actual['nombre']}!")
        else:
            print(f"❌ Error: {response.json().get('detail', 'Credenciales incorrectas')}")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
    input("Presione Enter para continuar...")

def registrar_usuario():
    print("\n📝 REGISTRO DE USUARIO")
    email = input("Email: ")
    password = input("Contraseña: ")
    nombre = input("Nombre completo: ")
    print("Roles: 1.COMPRADOR, 2.VENDEDOR, 3.REVENDEDOR, 4.DONADOR, 5.ADMIN")
    rol = {"1":"COMPRADOR", "2":"VENDEDOR", "3":"REVENDEDOR", "4":"DONADOR", "5":"ADMIN"}.get(input("Seleccione rol: "), "COMPRADOR")
    try:
        response = requests.post(f"{API_BASE}/usuarios/registro", json={"email": email, "password": password, "nombre": nombre, "rol": rol})
        if response.status_code == 200:
            print("✅ Usuario registrado exitosamente")
        else:
            print(f"❌ Error: {response.json().get('detail', 'No se pudo registrar')}")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
    input("Presione Enter para continuar...")

def logout():
    global usuario_actual
    usuario_actual = None
    print("👋 Sesión cerrada")
    input("Presione Enter para continuar...")

def listar_comentarios():
    print("\n📋 LISTA DE COMENTARIOS")
    try:
        response = requests.get(f"{API_BASE}/comentarios/")
        if response.status_code == 200:
            for c in response.json().get('comentarios', []):
                print(f"ID: {c['id']} | {c['usuario_email']} | ⭐{c['calificacion']} | 💬 {c['texto']}")
        else:
            print("❌ Error al obtener comentarios")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
    input("Presione Enter para continuar...")

def listar_productos():
    print("\n📋 LISTA DE PRODUCTOS")
    try:
        response = requests.get(f"{API_BASE}/productos/")
        if response.status_code == 200:
            for p in response.json().get('productos', []):
                print(f"ID: {p['id']} | {p['nombre']} | 💰${p['precio']} | 📂 {p['categoria']}")
        else:
            print("❌ Error al obtener productos")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
    input("Presione Enter para continuar...")

def ver_mi_perfil():
    if not usuario_actual: return
    try:
        response = requests.get(f"{API_BASE}/usuarios/{usuario_actual['email']}/perfil")
        if response.status_code == 200:
            perfil = response.json()['perfil']
            print(f"\n👤 MI PERFIL\n" + "-"*30)
            for key, value in perfil.items():
                print(f"{key.replace('_', ' ').capitalize()}: {value}")
        else:
            print("❌ Error al obtener perfil")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
    input("Presione Enter para continuar...")

def menu_admin():
    print("\n👑 PANEL DE ADMINISTRACIÓN")
    print("1. Ver Dashboard\n2. Listar Usuarios\n3. Volver")
    opcion = input("Seleccione: ")
    if opcion == "1": ver_dashboard_admin()
    elif opcion == "2": listar_usuarios_admin()

def ver_dashboard_admin():
    print("\n📊 DASHBOARD")
    try:
        response = requests.get(f"{API_BASE}/admin/dashboard/")
        if response.status_code == 200:
            for key, data in response.json().items():
                print(f"\n--- {key.upper()} ---")
                for sub_key, value in data.items():
                    print(f"{sub_key.replace('_', ' ').capitalize()}: {value}")
        else:
            print("❌ Error al cargar dashboard")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
    input("Presione Enter para continuar...")

def listar_usuarios_admin():
    print("\n👥 LISTA DE USUARIOS (ADMIN)")
    try:
        response = requests.get(f"{API_BASE}/admin/usuarios/")
        if response.status_code == 200:
            for u in response.json().get('usuarios', []):
                print(f"ID: {u['id']} | {u['email']} | {u['nombre']} | Rol: {u['rol']} | Estado: {u.get('estado', 'N/A')}")
        else:
            print("❌ Error al obtener usuarios")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
    input("Presione Enter para continuar...")

def main():
    while True:
        menu_principal()
        opcion = input("\nSeleccione una opción: ")
        if usuario_actual:
            opciones = {
                "1": listar_comentarios,
                "2": listar_productos,
                "3": ver_mi_perfil,
                "4": menu_admin if usuario_actual['rol'].upper() == 'ADMIN' else None,
                "5": None, # menu_reventa si se implementa
                "6": logout,
                "7": exit
            }
            accion = opciones.get(opcion)
            if accion:
                if opcion == '7': break
                accion()
                if opcion == '6': continue # Evita doble prompt tras logout
            else:
                print("❌ Opción inválida.")
        else:
            opciones = {"1": login, "2": registrar_usuario, "3": exit}
            accion = opciones.get(opcion)
            if accion:
                if opcion == '3': break
                accion()
            else:
                print("❌ Opción inválida.")

if __name__ == "__main__":
    main()
    print("👋 ¡Hasta luego!")
