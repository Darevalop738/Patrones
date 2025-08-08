from abc import ABC, abstractmethod
from modulos.usuarios.acceso_datos.usuario_dto import UsuarioDTO
import logging

# Configurar logging
logging.basicConfig(
    filename='modulos/usuarios/logs/notificaciones.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, usuario: UsuarioDTO, evento: str):
        pass

class UsuarioNotificador(Observador):
    def actualizar(self, usuario: UsuarioDTO, evento: str):
        if evento == "registro":
            logging.info(f"Notificación: Nuevo usuario registrado - {usuario.email}")
            print(f"✅ Usuario {usuario.nombre} ({usuario.email}) se ha registrado exitosamente")
        elif evento == "actualizacion":
            logging.info(f"Notificación: Usuario actualizado - {usuario.email}")
            print(f"📝 Perfil de {usuario.nombre} ({usuario.email}) ha sido actualizado")
        elif evento == "eliminacion":
            logging.info(f"Notificación: Usuario eliminado - {usuario.email}")
            print(f"🗑️ Usuario {usuario.nombre} ({usuario.email}) ha sido eliminado")
        elif evento == "cambio_password":
            logging.info(f"Notificación: Password cambiado - {usuario.email}")
            print(f"🔐 Password de {usuario.nombre} ({usuario.email}) ha sido cambiado")

class AdminUsuarioNotificador(Observador):
    def actualizar(self, usuario: UsuarioDTO, evento: str):
        if evento == "registro":
            logging.info(f"ADMIN: Nuevo usuario registrado - {usuario.email} - Rol: {usuario.rol}")
            print(f"👤 ADMIN: Nuevo {usuario.rol} registrado - {usuario.email}")
        elif evento == "actualizacion":
            logging.info(f"ADMIN: Usuario actualizado - {usuario.email} - Rol: {usuario.rol}")
            print(f"📊 ADMIN: {usuario.rol} actualizado - {usuario.email}")
        elif evento == "eliminacion":
            logging.info(f"ADMIN: Usuario eliminado - {usuario.email} - Rol: {usuario.rol}")
            print(f"⚠️ ADMIN: {usuario.rol} eliminado - {usuario.email}")
        elif evento == "cambio_password":
            logging.info(f"ADMIN: Password cambiado - {usuario.email}")
            print(f"🔒 ADMIN: Password cambiado para {usuario.rol} - {usuario.email}")

class EmailNotificador(Observador):
    def actualizar(self, usuario: UsuarioDTO, evento: str):
        if evento == "registro":
            logging.info(f"EMAIL: Enviando email de bienvenida a {usuario.email}")
            print(f"📧 Email de bienvenida enviado a {usuario.email}")
        elif evento == "cambio_password":
            logging.info(f"EMAIL: Enviando confirmación de cambio de password a {usuario.email}")
            print(f"📧 Confirmación de cambio de password enviada a {usuario.email}") 