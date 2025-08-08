from fastapi import APIRouter, Request, HTTPException
from modulos.administracion.acceso_datos.get_factory import obtener_fabrica
from modulos.administracion.acceso_datos.administracion_dto import UsuarioDTO, PublicacionDTO, CategoriaDTO, EstadisticaDTO, RolUsuario, EstadoPublicacion
from modulos.administracion.notificaciones.sujeto import AdministracionSubject
from modulos.administracion.notificaciones.observador import AdminNotificador, ModeradorNotificador
from datetime import datetime

dao = obtener_fabrica()
sujeto = AdministracionSubject()
sujeto.agregar_observador(AdminNotificador())
sujeto.agregar_observador(ModeradorNotificador())
router = APIRouter()

# ===== USUARIOS =====
@router.post("/usuarios/")
async def crear_usuario(req: Request):
    data = await req.json()
    usuario = UsuarioDTO(
        email=data["email"],
        nombre=data["nombre"],
        apellido=data["apellido"],
        rol=RolUsuario(data["rol"]),
        telefono=data.get("telefono", ""),
        direccion=data.get("direccion", "")
    )
    dao.guardar_usuario(usuario)
    sujeto.notificar_usuario(usuario)
    return {"mensaje": "Usuario creado correctamente."}

@router.get("/usuarios/")
def obtener_usuarios():
    return {"usuarios": [u.__dict__ for u in dao.obtener_usuarios_todos()]}

@router.get("/usuarios/{id}")
def obtener_usuario(id: int):
    usuario = dao.obtener_usuario_por_id(id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario.__dict__

@router.put("/usuarios/{id}")
async def actualizar_usuario(id: int, req: Request):
    data = await req.json()
    actualizado = UsuarioDTO(
        id=id,
        email=data["email"],
        nombre=data["nombre"],
        apellido=data["apellido"],
        rol=RolUsuario(data["rol"]),
        activo=data.get("activo", True),
        telefono=data.get("telefono", ""),
        direccion=data.get("direccion", "")
    )
    dao.actualizar_usuario(actualizado)
    return {"mensaje": "Usuario actualizado"}

@router.delete("/usuarios/{id}")
def eliminar_usuario(id: int):
    dao.eliminar_usuario(id)
    return {"mensaje": "Usuario eliminado"}

# ===== PUBLICACIONES =====
@router.post("/publicaciones/")
async def crear_publicacion(req: Request):
    data = await req.json()
    publicacion = PublicacionDTO(
        titulo=data["titulo"],
        descripcion=data["descripcion"],
        usuario_id=data["usuario_id"],
        categoria=data["categoria"],
        precio=float(data["precio"]),
        estado=EstadoPublicacion.PENDIENTE
    )
    dao.guardar_publicacion(publicacion)
    sujeto.notificar_publicacion(publicacion)
    return {"mensaje": "Publicación creada correctamente."}

@router.get("/publicaciones/")
def obtener_publicaciones():
    return {"publicaciones": [p.__dict__ for p in dao.obtener_publicaciones_todas()]}

@router.get("/publicaciones/{id}")
def obtener_publicacion(id: int):
    publicacion = dao.obtener_publicacion_por_id(id)
    if not publicacion:
        raise HTTPException(status_code=404, detail="Publicación no encontrada")
    return publicacion.__dict__

@router.put("/publicaciones/{id}/moderar")
async def moderar_publicacion(id: int, req: Request):
    data = await req.json()
    publicacion = dao.obtener_publicacion_por_id(id)
    if not publicacion:
        raise HTTPException(status_code=404, detail="Publicación no encontrada")
    
    publicacion.estado = EstadoPublicacion(data["estado"])
    publicacion.fecha_moderacion = datetime.now()
    publicacion.moderador_id = data["moderador_id"]
    
    dao.actualizar_publicacion(publicacion)
    sujeto.notificar_moderacion(publicacion)
    return {"mensaje": "Publicación moderada"}

@router.delete("/publicaciones/{id}")
def eliminar_publicacion(id: int):
    dao.eliminar_publicacion(id)
    return {"mensaje": "Publicación eliminada"}

# ===== CATEGORÍAS =====
@router.post("/categorias/")
async def crear_categoria(req: Request):
    data = await req.json()
    categoria = CategoriaDTO(
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        activa=data.get("activa", True),
        padre_id=data.get("padre_id")
    )
    dao.guardar_categoria(categoria)
    return {"mensaje": "Categoría creada correctamente."}

@router.get("/categorias/")
def obtener_categorias():
    return {"categorias": [c.__dict__ for c in dao.obtener_categorias_todas()]}

@router.put("/categorias/{id}")
async def actualizar_categoria(id: int, req: Request):
    data = await req.json()
    actualizada = CategoriaDTO(
        id=id,
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        activa=data.get("activa", True),
        padre_id=data.get("padre_id")
    )
    dao.actualizar_categoria(actualizada)
    return {"mensaje": "Categoría actualizada"}

@router.delete("/categorias/{id}")
def eliminar_categoria(id: int):
    dao.eliminar_categoria(id)
    return {"mensaje": "Categoría eliminada"}

# ===== ESTADÍSTICAS =====
@router.post("/estadisticas/")
async def crear_estadistica(req: Request):
    data = await req.json()
    estadistica = EstadisticaDTO(
        tipo=data["tipo"],
        valor=float(data["valor"]),
        periodo=data["periodo"],
        descripcion=data.get("descripcion", "")
    )
    dao.guardar_estadistica(estadistica)
    return {"mensaje": "Estadística creada correctamente."}

@router.get("/estadisticas/")
def obtener_estadisticas(tipo: str, periodo: str):
    # Usar el nuevo método del DAO para obtener los datos filtrados directamente
    resultados = dao.obtener_estadisticas_filtradas(tipo, periodo)
    return [e.__dict__ for e in resultados]


# ===== DASHBOARD =====
@router.get("/dashboard/")
def obtener_dashboard():
    """Endpoint para obtener estadísticas del dashboard"""
    try:
        usuarios = dao.obtener_usuarios_todos()
        publicaciones = dao.obtener_publicaciones_todas()
        categorias = dao.obtener_categorias_todas()
        
        # Calcular estadísticas básicas
        total_usuarios = len(usuarios)
        usuarios_activos = len([u for u in usuarios if u.activo])
        total_publicaciones = len(publicaciones)
        publicaciones_pendientes = len([p for p in publicaciones if p.estado == EstadoPublicacion.PENDIENTE])
        categorias_activas = len([c for c in categorias if c.activa])
        
        return {
            "resumen": {
                "total_usuarios": total_usuarios,
                "usuarios_activos": usuarios_activos,
                "total_publicaciones": total_publicaciones,
                "publicaciones_pendientes": publicaciones_pendientes,
                "categorias_activas": categorias_activas
            },
            "usuarios_por_rol": {
                "admin": len([u for u in usuarios if u.rol == RolUsuario.ADMIN]),
                "vendedor": len([u for u in usuarios if u.rol == RolUsuario.VENDEDOR]),
                "comprador": len([u for u in usuarios if u.rol == RolUsuario.COMPRADOR]),
                "revendedor": len([u for u in usuarios if u.rol == RolUsuario.REVENDEDOR]),
                "donador": len([u for u in usuarios if u.rol == RolUsuario.DONADOR])
            },
            "publicaciones_por_estado": {
                "pendiente": len([p for p in publicaciones if p.estado == EstadoPublicacion.PENDIENTE]),
                "aprobada": len([p for p in publicaciones if p.estado == EstadoPublicacion.APROBADA]),
                "rechazada": len([p for p in publicaciones if p.estado == EstadoPublicacion.RECHAZADA])
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener dashboard: {str(e)}") 