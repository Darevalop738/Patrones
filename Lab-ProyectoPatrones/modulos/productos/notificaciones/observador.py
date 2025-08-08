import logging
from abc import ABC, abstractmethod

# Configurar logging para guardar notificaciones en archivo
logging.basicConfig(
    filename="modulos/productos/logs/notificaciones_productos.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, producto):
        pass

class ProductoNotificador(Observador):
    def actualizar(self, producto):
        mensaje = f"[Producto] Se registró un nuevo producto: {producto.nombre} - ${producto.precio}"
        print(mensaje)
        logging.info(mensaje)

class AdminProductoNotificador(Observador):
    def actualizar(self, producto):
        mensaje = f"[Admin Producto] Nuevo producto agregado: {producto.nombre} en categoría {producto.categoria} con precio ${producto.precio}"
        print(mensaje)
        logging.info(mensaje) 