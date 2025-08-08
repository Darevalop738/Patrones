from abc import ABC, abstractmethod
from modulos.reventa.acceso_datos.reventa_dto import LoteDTO, InventarioRevendedorDTO, PedidoRevendedorDTO, VentaRevendedorDTO
import logging

# Configurar logging
logging.basicConfig(
    filename='modulos/reventa/logs/notificaciones.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, data, evento: str):
        pass

class ReventaNotificador(Observador):
    def actualizar(self, data, evento: str):
        if evento == "lote_creado":
            logging.info(f"Notificación: Nuevo lote creado - {data.nombre} por {data.revendedor_email}")
            print(f"📦 Nuevo lote '{data.nombre}' creado por {data.revendedor_email}")
        elif evento == "lote_actualizado":
            logging.info(f"Notificación: Lote actualizado - {data.nombre}")
            print(f"📝 Lote '{data.nombre}' actualizado")
        elif evento == "lote_eliminado":
            logging.info(f"Notificación: Lote eliminado - {data.nombre}")
            print(f"🗑️ Lote '{data.nombre}' eliminado")
        elif evento == "inventario_agregado":
            logging.info(f"Notificación: Item agregado al inventario - {data.lote_id}")
            print(f"📋 Item agregado al inventario de {data.revendedor_email}")
        elif evento == "inventario_actualizado":
            logging.info(f"Notificación: Inventario actualizado - {data.id}")
            print(f"📊 Inventario actualizado para {data.revendedor_email}")
        elif evento == "pedido_creado":
            logging.info(f"Notificación: Nuevo pedido creado - {data.id}")
            print(f"🛒 Nuevo pedido #{data.id} creado por {data.revendedor_email}")
        elif evento == "estado_pedido_cambiado":
            logging.info(f"Notificación: Estado de pedido cambiado - {data}")
            print(f"🔄 Estado de pedido actualizado a {data}")
        elif evento == "venta_registrada":
            logging.info(f"Notificación: Venta registrada - {data.id}")
            print(f"💰 Venta #{data.id} registrada por {data.revendedor_email}")

class AdminReventaNotificador(Observador):
    def actualizar(self, data, evento: str):
        if evento == "lote_creado":
            logging.info(f"ADMIN: Nuevo lote creado - {data.nombre} - Precio: ${data.precio_lote}")
            print(f"👤 ADMIN: Nuevo lote '{data.nombre}' - ${data.precio_lote}")
        elif evento == "lote_actualizado":
            logging.info(f"ADMIN: Lote actualizado - {data.nombre} - Estado: {data.estado}")
            print(f"📊 ADMIN: Lote '{data.nombre}' actualizado - Estado: {data.estado}")
        elif evento == "lote_eliminado":
            logging.info(f"ADMIN: Lote eliminado - {data.nombre}")
            print(f"⚠️ ADMIN: Lote '{data.nombre}' eliminado")
        elif evento == "inventario_agregado":
            logging.info(f"ADMIN: Inventario agregado - Revendedor: {data.revendedor_email}")
            print(f"📋 ADMIN: Inventario agregado para {data.revendedor_email}")
        elif evento == "inventario_actualizado":
            logging.info(f"ADMIN: Inventario actualizado - {data.revendedor_email}")
            print(f"📊 ADMIN: Inventario actualizado para {data.revendedor_email}")
        elif evento == "pedido_creado":
            logging.info(f"ADMIN: Nuevo pedido - {data.revendedor_email} - ${data.precio_total}")
            print(f"🛒 ADMIN: Nuevo pedido de {data.revendedor_email} - ${data.precio_total}")
        elif evento == "estado_pedido_cambiado":
            logging.info(f"ADMIN: Estado pedido cambiado - {data}")
            print(f"🔄 ADMIN: Estado de pedido actualizado - {data}")
        elif evento == "venta_registrada":
            logging.info(f"ADMIN: Venta registrada - {data.revendedor_email} - ${data.precio_total}")
            print(f"💰 ADMIN: Venta de {data.revendedor_email} - ${data.precio_total}")

class EmailReventaNotificador(Observador):
    def actualizar(self, data, evento: str):
        if evento == "pedido_creado":
            logging.info(f"EMAIL: Enviando confirmación de pedido a {data.revendedor_email}")
            print(f"📧 Email de confirmación de pedido enviado a {data.revendedor_email}")
        elif evento == "estado_pedido_cambiado":
            logging.info(f"EMAIL: Enviando actualización de estado a {data}")
            print(f"📧 Email de actualización de estado enviado")
        elif evento == "venta_registrada":
            logging.info(f"EMAIL: Enviando confirmación de venta a {data.revendedor_email}")
            print(f"📧 Email de confirmación de venta enviado a {data.revendedor_email}") 