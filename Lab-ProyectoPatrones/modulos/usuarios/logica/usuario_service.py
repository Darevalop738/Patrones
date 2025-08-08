from fastapi import APIRouter, Request, HTTPException
from modulos.usuarios.acceso_datos.get_factory import obtener_fabrica
from modulos.usuarios.acceso_datos.usuario_dto import UsuarioDTO, PerfilUsuarioDTO, HistorialCompraDTO, HistorialPublicacionDTO
from modulos.usuarios.notificaciones.sujeto import UsuarioSubject
from modulos.usuarios.notificaciones.observador import UsuarioNotificador, AdminUsuarioNotificador
import hashlib
import json

dao = obtener_fabrica()
sujeto = UsuarioSubject()
sujeto.agregar_observador(UsuarioNotificador())
sujeto.agregar_observador(AdminUsuarioNotificador())

router = APIRouter()

@router.post("/registro")
async def registrar_usuario(req: Request):
    """Registrar un nuevo usuario"""
    try:
        data = await req.json()
        
        # Validar datos requeridos
        if not all(key in data for key in ["email", "password", "nombre", "rol"]):
            raise HTTPException(status_code=400, detail="Faltan datos requeridos")
        
        # Verificar si el usuario ya existe
        if dao.obtener_por_email(data["email"]):
            raise HTTPException(status_code=409, detail="El email ya está registrado")
        
        # Construir DTO con password en texto para que el DAO hashee
        usuario = UsuarioDTO(
            email=data["email"],
            password=data["password"],
            nombre=data["nombre"],
            rol=data["rol"],
            telefono=data.get("telefono", ""),
            direccion=data.get("direccion", "")
        )
        
        dao.guardar(usuario)
        sujeto.notificar_registro(usuario)
        
        return {"mensaje": "Usuario registrado correctamente", "email": usuario.email}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.post("/login")
async def login_usuario(req: Request):
    """Autenticar un usuario"""
    try:
        data = await req.json()
        
        if not all(key in data for key in ["email", "password"]):
            raise HTTPException(status_code=400, detail="Email y password son requeridos")
        
        # Verificar credenciales
        password_hash = hashlib.sha256(data["password"].encode()).hexdigest()
        usuario = dao.autenticar(data["email"], password_hash)
        
        if not usuario:
            raise HTTPException(status_code=401, detail="Credenciales inválidas")
        
        if str(usuario.estado).lower() not in ("EstadoUsuario.ACTIVO".lower(), "activo"):
            raise HTTPException(status_code=403, detail="Usuario inactivo")
        
        return {
            "mensaje": "Login exitoso",
            "usuario": {
                "email": usuario.email,
                "nombre": usuario.nombre,
                "rol": usuario.rol,
                "estado": usuario.estado
            }
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/")
async def listar_usuarios():
    """Obtener todos los usuarios (solo admin)"""
    try:
        usuarios = dao.obtener_todos()
        return {"usuarios": [usuario.__dict__ for usuario in usuarios]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/{email}")
async def obtener_usuario(email: str):
    """Obtener usuario por email"""
    try:
        usuario = dao.obtener_por_email(email)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        return {"usuario": usuario.__dict__}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.put("/{email}")
async def actualizar_usuario(email: str, req: Request):
    """Actualizar datos de usuario"""
    try:
        data = await req.json()
        usuario = dao.obtener_por_email(email)
        
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        # Actualizar campos permitidos
        if "nombre" in data:
            usuario.nombre = data["nombre"]
        if "telefono" in data:
            usuario.telefono = data["telefono"]
        if "direccion" in data:
            usuario.direccion = data["direccion"]
        if "rol" in data:
            usuario.rol = data["rol"]
        
        dao.actualizar(usuario)
        sujeto.notificar_actualizacion(usuario)
        
        return {"mensaje": "Usuario actualizado correctamente"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.delete("/{email}")
async def eliminar_usuario(email: str):
    """Eliminar usuario (cambiar estado a INACTIVO)"""
    try:
        usuario = dao.obtener_por_email(email)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        usuario.estado = "INACTIVO"
        dao.actualizar(usuario)
        sujeto.notificar_eliminacion(usuario)
        
        return {"mensaje": "Usuario eliminado correctamente"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.post("/{email}/cambiar-password")
async def cambiar_password(email: str, req: Request):
    """Cambiar contraseña de usuario"""
    try:
        data = await req.json()
        
        if not all(key in data for key in ["password_actual", "password_nuevo"]):
            raise HTTPException(status_code=400, detail="Password actual y nuevo son requeridos")
        
        usuario = dao.obtener_por_email(email)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        # Verificar password actual
        password_actual_hash = hashlib.sha256(data["password_actual"].encode()).hexdigest()
        if usuario.password != password_actual_hash:
            raise HTTPException(status_code=401, detail="Password actual incorrecto")
        
        # Cambiar password usando el método específico del DAO
        dao.cambiar_password(usuario.id, data["password_nuevo"])
        sujeto.notificar_cambio_password(usuario)
        
        return {"mensaje": "Password cambiado correctamente"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/{email}/perfil")
async def obtener_perfil(email: str):
    """Obtener perfil completo del usuario"""
    try:
        usuario = dao.obtener_por_email(email)
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        
        # Obtener historiales
        historial_compras = dao.obtener_historial_compras(email)
        historial_publicaciones = dao.obtener_historial_publicaciones(email)
        
        perfil = PerfilUsuarioDTO(
            email=usuario.email,
            nombre=usuario.nombre,
            rol=usuario.rol,
            telefono=usuario.telefono,
            direccion=usuario.direccion,
            estado=usuario.estado,
            fecha_registro=usuario.fecha_registro,
            historial_compras=historial_compras,
            historial_publicaciones=historial_publicaciones
        )
        
        return {"perfil": perfil.__dict__}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/{email}/historial-compras")
async def obtener_historial_compras(email: str):
    """Obtener historial de compras del usuario"""
    try:
        historial = dao.obtener_historial_compras(email)
        return {"historial_compras": [compra.__dict__ for compra in historial]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@router.get("/{email}/historial-publicaciones")
async def obtener_historial_publicaciones(email: str):
    """Obtener historial de publicaciones del usuario"""
    try:
        historial = dao.obtener_historial_publicaciones(email)
        return {"historial_publicaciones": [pub.__dict__ for pub in historial]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}") 