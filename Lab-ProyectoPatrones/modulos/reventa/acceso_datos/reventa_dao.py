from modulos.reventa.acceso_datos.reventa_dto import LoteDTO, InventarioRevendedorDTO, PedidoRevendedorDTO, VentaRevendedorDTO
from modulos.comentarios.acceso_datos.conexion import ConexionDB
from datetime import datetime
from typing import List, Optional

conn = None

class ReventaDAOMySQL:
    
    def guardar_lote(self, lote: LoteDTO) -> LoteDTO:
        """Guardar un nuevo lote"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                INSERT INTO lotes (nombre, descripcion, cantidad_piezas, precio_lote, 
                                 categoria, estado, fecha_creacion, revendedor_email)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            valores = (
                lote.nombre, lote.descripcion, lote.cantidad_piezas, lote.precio_lote,
                lote.categoria, lote.estado, lote.fecha_creacion, lote.revendedor_email
            )
            cursor.execute(query, valores)
            conn.commit()
            lote.id = cursor.lastrowid
            return lote
        except Exception as e:
            print(f"Error al guardar lote: {e}")
            raise
        finally:
            cursor.close()
    
    def obtener_todos_lotes(self) -> List[LoteDTO]:
        """Obtener todos los lotes disponibles"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = "SELECT * FROM lotes WHERE estado = 'DISPONIBLE' ORDER BY fecha_creacion DESC"
            cursor.execute(query)
            resultados = cursor.fetchall()
            
            lotes = []
            for row in resultados:
                lote = LoteDTO(
                    id=row['id'],
                    nombre=row['nombre'],
                    descripcion=row['descripcion'],
                    cantidad_piezas=row['cantidad_piezas'],
                    precio_lote=row['precio_lote'],
                    categoria=row['categoria'],
                    estado=row['estado'],
                    fecha_creacion=row['fecha_creacion'],
                    revendedor_email=row['revendedor_email']
                )
                lotes.append(lote)
            return lotes
        except Exception as e:
            print(f"Error al obtener lotes: {e}")
            raise
        finally:
            cursor.close()
    
    def obtener_lote_por_id(self, lote_id: int) -> Optional[LoteDTO]:
        """Obtener lote por ID"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = "SELECT * FROM lotes WHERE id = %s"
            cursor.execute(query, (lote_id,))
            resultado = cursor.fetchone()
            
            if resultado:
                return LoteDTO(
                    id=resultado['id'],
                    nombre=resultado['nombre'],
                    descripcion=resultado['descripcion'],
                    cantidad_piezas=resultado['cantidad_piezas'],
                    precio_lote=resultado['precio_lote'],
                    categoria=resultado['categoria'],
                    estado=resultado['estado'],
                    fecha_creacion=resultado['fecha_creacion'],
                    revendedor_email=resultado['revendedor_email']
                )
            return None
        except Exception as e:
            print(f"Error al obtener lote: {e}")
            raise
        finally:
            cursor.close()
    
    def actualizar_lote(self, lote: LoteDTO) -> bool:
        """Actualizar un lote"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                UPDATE lotes SET nombre = %s, descripcion = %s, cantidad_piezas = %s,
                               precio_lote = %s, categoria = %s, estado = %s
                WHERE id = %s
            """
            valores = (
                lote.nombre, lote.descripcion, lote.cantidad_piezas, lote.precio_lote,
                lote.categoria, lote.estado, lote.id
            )
            cursor.execute(query, valores)
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error al actualizar lote: {e}")
            raise
        finally:
            cursor.close()
    
    def eliminar_lote(self, lote_id: int) -> bool:
        """Eliminar un lote (cambiar estado a ELIMINADO)"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = "UPDATE lotes SET estado = 'ELIMINADO' WHERE id = %s"
            cursor.execute(query, (lote_id,))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error al eliminar lote: {e}")
            raise
        finally:
            cursor.close()
    
    def guardar_inventario(self, inventario: InventarioRevendedorDTO) -> InventarioRevendedorDTO:
        """Guardar inventario de revendedor"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                INSERT INTO inventario_revendedor (revendedor_email, lote_id, cantidad_disponible,
                                                 precio_venta, fecha_ingreso)
                VALUES (%s, %s, %s, %s, %s)
            """
            valores = (
                inventario.revendedor_email, inventario.lote_id, inventario.cantidad_disponible,
                inventario.precio_venta, inventario.fecha_ingreso
            )
            cursor.execute(query, valores)
            conn.commit()
            inventario.id = cursor.lastrowid
            return inventario
        except Exception as e:
            print(f"Error al guardar inventario: {e}")
            raise
        finally:
            cursor.close()
    
    def obtener_inventario_revendedor(self, revendedor_email: str) -> List[InventarioRevendedorDTO]:
        """Obtener inventario de un revendedor"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                SELECT ir.*, l.nombre as lote_nombre, l.descripcion as lote_descripcion
                FROM inventario_revendedor ir
                JOIN lotes l ON ir.lote_id = l.id
                WHERE ir.revendedor_email = %s AND ir.cantidad_disponible > 0
                ORDER BY ir.fecha_ingreso DESC
            """
            cursor.execute(query, (revendedor_email,))
            resultados = cursor.fetchall()
            
            inventario = []
            for row in resultados:
                item = InventarioRevendedorDTO(
                    id=row['id'],
                    revendedor_email=row['revendedor_email'],
                    lote_id=row['lote_id'],
                    cantidad_disponible=row['cantidad_disponible'],
                    precio_venta=row['precio_venta'],
                    fecha_ingreso=row['fecha_ingreso'],
                    lote_nombre=row['lote_nombre'],
                    lote_descripcion=row['lote_descripcion']
                )
                inventario.append(item)
            return inventario
        except Exception as e:
            print(f"Error al obtener inventario: {e}")
            raise
        finally:
            cursor.close()
    
    def actualizar_inventario(self, inventario: InventarioRevendedorDTO) -> bool:
        """Actualizar inventario"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                UPDATE inventario_revendedor 
                SET cantidad_disponible = %s, precio_venta = %s
                WHERE id = %s
            """
            valores = (inventario.cantidad_disponible, inventario.precio_venta, inventario.id)
            cursor.execute(query, valores)
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error al actualizar inventario: {e}")
            raise
        finally:
            cursor.close()
    
    def guardar_pedido(self, pedido: PedidoRevendedorDTO) -> PedidoRevendedorDTO:
        """Guardar un nuevo pedido"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                INSERT INTO pedidos_revendedor (revendedor_email, lote_id, cantidad_solicitada,
                                              precio_total, estado, fecha_pedido)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            valores = (
                pedido.revendedor_email, pedido.lote_id, pedido.cantidad_solicitada,
                pedido.precio_total, pedido.estado, pedido.fecha_pedido
            )
            cursor.execute(query, valores)
            conn.commit()
            pedido.id = cursor.lastrowid
            return pedido
        except Exception as e:
            print(f"Error al guardar pedido: {e}")
            raise
        finally:
            cursor.close()
    
    def obtener_pedidos_revendedor(self, revendedor_email: str) -> List[PedidoRevendedorDTO]:
        """Obtener pedidos de un revendedor"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                SELECT pr.*, l.nombre as lote_nombre
                FROM pedidos_revendedor pr
                JOIN lotes l ON pr.lote_id = l.id
                WHERE pr.revendedor_email = %s
                ORDER BY pr.fecha_pedido DESC
            """
            cursor.execute(query, (revendedor_email,))
            resultados = cursor.fetchall()
            
            pedidos = []
            for row in resultados:
                pedido = PedidoRevendedorDTO(
                    id=row['id'],
                    revendedor_email=row['revendedor_email'],
                    lote_id=row['lote_id'],
                    cantidad_solicitada=row['cantidad_solicitada'],
                    precio_total=row['precio_total'],
                    estado=row['estado'],
                    fecha_pedido=row['fecha_pedido'],
                    lote_nombre=row['lote_nombre']
                )
                pedidos.append(pedido)
            return pedidos
        except Exception as e:
            print(f"Error al obtener pedidos: {e}")
            raise
        finally:
            cursor.close()
    
    def actualizar_estado_pedido(self, pedido_id: int, nuevo_estado: str) -> bool:
        """Actualizar estado de un pedido"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = "UPDATE pedidos_revendedor SET estado = %s WHERE id = %s"
            cursor.execute(query, (nuevo_estado, pedido_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error al actualizar estado del pedido: {e}")
            raise
        finally:
            cursor.close()
    
    def guardar_venta(self, venta: VentaRevendedorDTO) -> VentaRevendedorDTO:
        """Guardar una nueva venta"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                INSERT INTO ventas_revendedor (revendedor_email, lote_id, cantidad_vendida,
                                             precio_unitario, precio_total, fecha_venta)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            valores = (
                venta.revendedor_email, venta.lote_id, venta.cantidad_vendida,
                venta.precio_unitario, venta.precio_total, venta.fecha_venta
            )
            cursor.execute(query, valores)
            conn.commit()
            venta.id = cursor.lastrowid
            return venta
        except Exception as e:
            print(f"Error al guardar venta: {e}")
            raise
        finally:
            cursor.close()
    
    def obtener_ventas_revendedor(self, revendedor_email: str) -> List[VentaRevendedorDTO]:
        """Obtener ventas de un revendedor"""
        try:
            conn = ConexionDB().obtener_conexion()
            cursor = conn.cursor()
            query = """
                SELECT vr.*, l.nombre as lote_nombre
                FROM ventas_revendedor vr
                JOIN lotes l ON vr.lote_id = l.id
                WHERE vr.revendedor_email = %s
                ORDER BY vr.fecha_venta DESC
            """
            cursor.execute(query, (revendedor_email,))
            resultados = cursor.fetchall()
            
            ventas = []
            for row in resultados:
                venta = VentaRevendedorDTO(
                    id=row['id'],
                    revendedor_email=row['revendedor_email'],
                    lote_id=row['lote_id'],
                    cantidad_vendida=row['cantidad_vendida'],
                    precio_unitario=row['precio_unitario'],
                    precio_total=row['precio_total'],
                    fecha_venta=row['fecha_venta'],
                    lote_nombre=row['lote_nombre']
                )
                ventas.append(venta)
            return ventas
        except Exception as e:
            print(f"Error al obtener ventas: {e}")
            raise
        finally:
            cursor.close() 