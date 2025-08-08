from fastapi import APIRouter, Request, HTTPException
from modulos.reventa.acceso_datos.get_factory import obtener_fabrica
from modulos.reventa.acceso_datos.reventa_dto import LoteDTO, InventarioRevendedorDTO, PedidoRevendedorDTO, VentaRevendedorDTO
from modulos.reventa.notificaciones.sujeto import ReventaSubject
from modulos.reventa.notificaciones.observador import ReventaNotificador, AdminReventaNotificador
from datetime import datetime
import json

dao = obtener_fabrica()
sujeto = ReventaSubject()
sujeto.agregar_observador(ReventaNotificador())
sujeto.agregar_observador(AdminReventaNotificador())

router = APIRouter()

# Endpoints para Lotes
@router.post("/lotes")
async def crear_lote(req: Request):
    """Crear un nuevo lote"""
    try:
        data = await req.json()
        
        if not all(key in data for key in ["nombre", "descripcion", "cantidad_piezas", "precio_lote", "categoria", "revendedor_email"]):
            raise HTTPException(status_code=400, detail="Faltan datos requeridos")
        
        lote = LoteDTO(
            nombre=data["nombre"],
            descripcion=data["descripcion"],
            cantidad_piezas=int(data["cantidad_piezas"]),
            precio_lote=float(data["precio_lote"]),
            categoria=data["categoria"],
            estado="DISPONIBLE",
            fecha_creacion=datetime.now(),
            revendedor_email=data["revendedor_email"]
        )
        
        dao.guardar_lote(lote)
        sujeto.notificar_lote_creado(lote)
        
        return {"mensaje": "Lote creado correctamente", "lote_id": lote.id}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/lotes")
async def listar_lotes():
    """Obtener todos los lotes disponibles"""
    try:
        lotes = dao.obtener_todos_lotes()
        return {"lotes": [lote.__dict__ for lote in lotes]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/lotes/{lote_id}")
async def obtener_lote(lote_id: int):
    """Obtener lote por ID"""
    try:
        lote = dao.obtener_lote_por_id(lote_id)
        if not lote:
            raise HTTPException(status_code=404, detail="Lote no encontrado")
        
        return {"lote": lote.__dict__}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.put("/lotes/{lote_id}")
async def actualizar_lote(lote_id: int, req: Request):
    """Actualizar un lote"""
    try:
        data = await req.json()
        lote = dao.obtener_lote_por_id(lote_id)
        
        if not lote:
            raise HTTPException(status_code=404, detail="Lote no encontrado")
        
        # Actualizar campos permitidos
        if "nombre" in data:
            lote.nombre = data["nombre"]
        if "descripcion" in data:
            lote.descripcion = data["descripcion"]
        if "cantidad_piezas" in data:
            lote.cantidad_piezas = int(data["cantidad_piezas"])
        if "precio_lote" in data:
            lote.precio_lote = float(data["precio_lote"])
        if "categoria" in data:
            lote.categoria = data["categoria"]
        if "estado" in data:
            lote.estado = data["estado"]
        
        dao.actualizar_lote(lote)
        sujeto.notificar_lote_actualizado(lote)
        
        return {"mensaje": "Lote actualizado correctamente"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.delete("/lotes/{lote_id}")
async def eliminar_lote(lote_id: int):
    """Eliminar un lote"""
    try:
        lote = dao.obtener_lote_por_id(lote_id)
        if not lote:
            raise HTTPException(status_code=404, detail="Lote no encontrado")
        
        dao.eliminar_lote(lote_id)
        sujeto.notificar_lote_eliminado(lote)
        
        return {"mensaje": "Lote eliminado correctamente"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

# Endpoints para Inventario
@router.post("/inventario")
async def agregar_inventario(req: Request):
    """Agregar item al inventario de revendedor"""
    try:
        data = await req.json()
        
        if not all(key in data for key in ["revendedor_email", "lote_id", "cantidad_disponible", "precio_venta"]):
            raise HTTPException(status_code=400, detail="Faltan datos requeridos")
        
        inventario = InventarioRevendedorDTO(
            revendedor_email=data["revendedor_email"],
            lote_id=int(data["lote_id"]),
            cantidad_disponible=int(data["cantidad_disponible"]),
            precio_venta=float(data["precio_venta"]),
            fecha_ingreso=datetime.now()
        )
        
        dao.guardar_inventario(inventario)
        sujeto.notificar_inventario_agregado(inventario)
        
        return {"mensaje": "Item agregado al inventario", "inventario_id": inventario.id}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/inventario/{revendedor_email}")
async def obtener_inventario(revendedor_email: str):
    """Obtener inventario de un revendedor"""
    try:
        inventario = dao.obtener_inventario_revendedor(revendedor_email)
        return {"inventario": [item.__dict__ for item in inventario]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.put("/inventario/{inventario_id}")
async def actualizar_inventario(inventario_id: int, req: Request):
    """Actualizar cantidad o precio de inventario"""
    try:
        data = await req.json()
        
        # Buscar el inventario actual
        inventario = dao.obtener_inventario_revendedor(data.get("revendedor_email", ""))
        item_actual = None
        for item in inventario:
            if item.id == inventario_id:
                item_actual = item
                break
        
        if not item_actual:
            raise HTTPException(status_code=404, detail="Item de inventario no encontrado")
        
        # Actualizar campos
        if "cantidad_disponible" in data:
            item_actual.cantidad_disponible = int(data["cantidad_disponible"])
        if "precio_venta" in data:
            item_actual.precio_venta = float(data["precio_venta"])
        
        dao.actualizar_inventario(item_actual)
        sujeto.notificar_inventario_actualizado(item_actual)
        
        return {"mensaje": "Inventario actualizado correctamente"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

# Endpoints para Pedidos
@router.post("/pedidos")
async def crear_pedido(req: Request):
    """Crear un nuevo pedido"""
    try:
        data = await req.json()
        
        if not all(key in data for key in ["revendedor_email", "lote_id", "cantidad_solicitada"]):
            raise HTTPException(status_code=400, detail="Faltan datos requeridos")
        
        # Obtener información del lote para calcular precio
        lote = dao.obtener_lote_por_id(int(data["lote_id"]))
        if not lote:
            raise HTTPException(status_code=404, detail="Lote no encontrado")
        
        cantidad = int(data["cantidad_solicitada"])
        precio_total = lote.precio_lote * cantidad
        
        pedido = PedidoRevendedorDTO(
            revendedor_email=data["revendedor_email"],
            lote_id=int(data["lote_id"]),
            cantidad_solicitada=cantidad,
            precio_total=precio_total,
            estado="PENDIENTE",
            fecha_pedido=datetime.now()
        )
        
        dao.guardar_pedido(pedido)
        sujeto.notificar_pedido_creado(pedido)
        
        return {"mensaje": "Pedido creado correctamente", "pedido_id": pedido.id}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/pedidos/{revendedor_email}")
async def obtener_pedidos(revendedor_email: str):
    """Obtener pedidos de un revendedor"""
    try:
        pedidos = dao.obtener_pedidos_revendedor(revendedor_email)
        return {"pedidos": [pedido.__dict__ for pedido in pedidos]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.put("/pedidos/{pedido_id}/estado")
async def actualizar_estado_pedido(pedido_id: int, req: Request):
    """Actualizar estado de un pedido"""
    try:
        data = await req.json()
        
        if "nuevo_estado" not in data:
            raise HTTPException(status_code=400, detail="Nuevo estado es requerido")
        
        nuevo_estado = data["nuevo_estado"]
        estados_validos = ["PENDIENTE", "APROBADO", "EN_PROCESO", "ENVIADO", "ENTREGADO", "CANCELADO"]
        
        if nuevo_estado not in estados_validos:
            raise HTTPException(status_code=400, detail="Estado no válido")
        
        dao.actualizar_estado_pedido(pedido_id, nuevo_estado)
        sujeto.notificar_estado_pedido_cambiado(pedido_id, nuevo_estado)
        
        return {"mensaje": "Estado del pedido actualizado correctamente"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

# Endpoints para Ventas
@router.post("/ventas")
async def registrar_venta(req: Request):
    """Registrar una nueva venta"""
    try:
        data = await req.json()
        
        if not all(key in data for key in ["revendedor_email", "lote_id", "cantidad_vendida", "precio_unitario"]):
            raise HTTPException(status_code=400, detail="Faltan datos requeridos")
        
        cantidad = int(data["cantidad_vendida"])
        precio_unitario = float(data["precio_unitario"])
        precio_total = cantidad * precio_unitario
        
        venta = VentaRevendedorDTO(
            revendedor_email=data["revendedor_email"],
            lote_id=int(data["lote_id"]),
            cantidad_vendida=cantidad,
            precio_unitario=precio_unitario,
            precio_total=precio_total,
            fecha_venta=datetime.now()
        )
        
        dao.guardar_venta(venta)
        sujeto.notificar_venta_registrada(venta)
        
        return {"mensaje": "Venta registrada correctamente", "venta_id": venta.id}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/ventas/{revendedor_email}")
async def obtener_ventas(revendedor_email: str):
    """Obtener ventas de un revendedor"""
    try:
        ventas = dao.obtener_ventas_revendedor(revendedor_email)
        return {"ventas": [venta.__dict__ for venta in ventas]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

# Endpoint para estadísticas de revendedor
@router.get("/estadisticas/{revendedor_email}")
async def obtener_estadisticas(revendedor_email: str):
    """Obtener estadísticas de un revendedor"""
    try:
        # Obtener datos
        inventario = dao.obtener_inventario_revendedor(revendedor_email)
        pedidos = dao.obtener_pedidos_revendedor(revendedor_email)
        ventas = dao.obtener_ventas_revendedor(revendedor_email)
        
        # Calcular estadísticas
        total_inventario = sum(item.cantidad_disponible for item in inventario)
        total_pedidos = len(pedidos)
        pedidos_pendientes = len([p for p in pedidos if p.estado == "PENDIENTE"])
        total_ventas = sum(venta.precio_total for venta in ventas)
        cantidad_ventas = len(ventas)
        
        estadisticas = {
            "revendedor_email": revendedor_email,
            "total_items_inventario": total_inventario,
            "total_pedidos": total_pedidos,
            "pedidos_pendientes": pedidos_pendientes,
            "total_ventas": total_ventas,
            "cantidad_ventas": cantidad_ventas,
            "promedio_venta": total_ventas / cantidad_ventas if cantidad_ventas > 0 else 0
        }
        
        return {"estadisticas": estadisticas}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}") 