from datetime import datetime
from enum import Enum

class RolUsuario(Enum):
    VENDEDOR = "vendedor"
    COMPRADOR = "comprador"
    REVENDEDOR = "revendedor"
    DONADOR = "donador"
    ADMIN = "admin"

class EstadoUsuario(Enum):
    ACTIVO = "activo"
    INACTIVO = "inactivo"
    SUSPENDIDO = "suspendido"
    PENDIENTE_VERIFICACION = "pendiente_verificacion"

class UsuarioDTO:
    def __init__(self, id=None, email="", password="", nombre="", apellido="", 
                 rol=RolUsuario.COMPRADOR, estado=EstadoUsuario.PENDIENTE_VERIFICACION,
                 fecha_registro=None, fecha_ultimo_login=None, telefono="", 
                 direccion="", documento_identidad="", fecha_nacimiento=None):
        self.id = id
        self.email = email
        self.password = password
        self.nombre = nombre
        self.apellido = apellido
        self.rol = rol
        self.estado = estado
        self.fecha_registro = fecha_registro or datetime.now()
        self.fecha_ultimo_login = fecha_ultimo_login
        self.telefono = telefono
        self.direccion = direccion
        self.documento_identidad = documento_identidad
        self.fecha_nacimiento = fecha_nacimiento

    def __str__(self):
        return f"UsuarioDTO(id={self.id}, email='{self.email}', nombre='{self.nombre}', rol={self.rol})"

class HistorialCompraDTO:
    def __init__(self, id=None, usuario_id=None, producto_id=None, cantidad=1,
                 precio_unitario=0.0, fecha_compra=None, estado="completada"):
        self.id = id
        self.usuario_id = usuario_id
        self.producto_id = producto_id
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.fecha_compra = fecha_compra or datetime.now()
        self.estado = estado

    def __str__(self):
        return f"HistorialCompraDTO(usuario_id={self.usuario_id}, producto_id={self.producto_id}, fecha={self.fecha_compra})"

class HistorialPublicacionDTO:
    def __init__(self, id=None, usuario_id=None, titulo="", descripcion="",
                 precio=0.0, categoria="", fecha_publicacion=None, estado="activa"):
        self.id = id
        self.usuario_id = usuario_id
        self.titulo = titulo
        self.descripcion = descripcion
        self.precio = precio
        self.categoria = categoria
        self.fecha_publicacion = fecha_publicacion or datetime.now()
        self.estado = estado

    def __str__(self):
        return f"HistorialPublicacionDTO(usuario_id={self.usuario_id}, titulo='{self.titulo}', fecha={self.fecha_publicacion})"

class PerfilUsuarioDTO:
    def __init__(self, id=None, usuario_id=None, foto_perfil="", biografia="",
                 preferencias="", redes_sociales="", fecha_actualizacion=None):
        self.id = id
        self.usuario_id = usuario_id
        self.foto_perfil = foto_perfil
        self.biografia = biografia
        self.preferencias = preferencias
        self.redes_sociales = redes_sociales
        self.fecha_actualizacion = fecha_actualizacion or datetime.now()

    def __str__(self):
        return f"PerfilUsuarioDTO(usuario_id={self.usuario_id}, biografia='{self.biografia}')" 