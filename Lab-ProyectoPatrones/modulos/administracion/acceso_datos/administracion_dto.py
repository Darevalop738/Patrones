from datetime import datetime
from enum import Enum

class RolUsuario(Enum):
    ADMIN = "admin"
    VENDEDOR = "vendedor"
    COMPRADOR = "comprador"
    REVENDEDOR = "revendedor"
    DONADOR = "donador"

class EstadoPublicacion(Enum):
    PENDIENTE = "pendiente"
    APROBADA = "aprobada"
    RECHAZADA = "rechazada"
    ELIMINADA = "eliminada"

class UsuarioDTO:
    def __init__(self, id=None, email="", nombre="", apellido="", rol=RolUsuario.COMPRADOR, 
                 fecha_registro=None, activo=True, telefono="", direccion=""):
        self.id = id
        self.email = email
        self.nombre = nombre
        self.apellido = apellido
        self.rol = rol
        self.fecha_registro = fecha_registro or datetime.now()
        self.activo = activo
        self.telefono = telefono
        self.direccion = direccion

    def __str__(self):
        return f"UsuarioDTO(id={self.id}, email='{self.email}', nombre='{self.nombre}', rol={self.rol})"

class PublicacionDTO:
    def __init__(self, id=None, titulo="", descripcion="", usuario_id=None, 
                 categoria="", precio=0.0, estado=EstadoPublicacion.PENDIENTE, 
                 fecha_creacion=None, fecha_moderacion=None, moderador_id=None):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.usuario_id = usuario_id
        self.categoria = categoria
        self.precio = precio
        self.estado = estado
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.fecha_moderacion = fecha_moderacion
        self.moderador_id = moderador_id

    def __str__(self):
        return f"PublicacionDTO(id={self.id}, titulo='{self.titulo}', estado={self.estado})"

class CategoriaDTO:
    def __init__(self, id=None, nombre="", descripcion="", activa=True, 
                 fecha_creacion=None, padre_id=None):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.activa = activa
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.padre_id = padre_id

    def __str__(self):
        return f"CategoriaDTO(id={self.id}, nombre='{self.nombre}', activa={self.activa})"

class EstadisticaDTO:
    def __init__(self, id=None, tipo="", valor=0.0, fecha=None, 
                 periodo="", descripcion=""):
        self.id = id
        self.tipo = tipo  # ventas, donaciones, usuarios, etc.
        self.valor = valor
        self.fecha = fecha or datetime.now()
        self.periodo = periodo  # diario, semanal, mensual, anual
        self.descripcion = descripcion

    def __str__(self):
        return f"EstadisticaDTO(tipo='{self.tipo}', valor={self.valor}, periodo='{self.periodo}')" 