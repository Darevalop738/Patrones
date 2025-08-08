import logging
from abc import ABC, abstractmethod

# Configurar logging para guardar notificaciones en archivo
logging.basicConfig(
    filename="modulos/administracion/logs/notificaciones_admin.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Observador(ABC):
    @abstractmethod
    def actualizar_usuario(self, usuario):
        pass
    
    @abstractmethod
    def actualizar_publicacion(self, publicacion):
        pass
    
    @abstractmethod
    def actualizar_moderacion(self, publicacion):
        pass

class AdminNotificador(Observador):
    def actualizar_usuario(self, usuario):
        mensaje = f"[Admin] Nuevo usuario registrado: {usuario.nombre} {usuario.apellido} - Rol: {usuario.rol.value}"
        print(mensaje)
        logging.info(mensaje)

    def actualizar_publicacion(self, publicacion):
        mensaje = f"[Admin] Nueva publicación creada: {publicacion.titulo} - Estado: {publicacion.estado.value}"
        print(mensaje)
        logging.info(mensaje)

    def actualizar_moderacion(self, publicacion):
        mensaje = f"[Admin] Publicación moderada: {publicacion.titulo} - Nuevo estado: {publicacion.estado.value}"
        print(mensaje)
        logging.info(mensaje)

class ModeradorNotificador(Observador):
    def actualizar_usuario(self, usuario):
        mensaje = f"[Moderador] Usuario registrado: {usuario.email} - Requiere verificación"
        print(mensaje)
        logging.info(mensaje)

    def actualizar_publicacion(self, publicacion):
        mensaje = f"[Moderador] Nueva publicación pendiente de moderación: {publicacion.titulo}"
        print(mensaje)
        logging.info(mensaje)

    def actualizar_moderacion(self, publicacion):
        mensaje = f"[Moderador] Publicación {publicacion.titulo} moderada por ID: {publicacion.moderador_id}"
        print(mensaje)
        logging.info(mensaje) 