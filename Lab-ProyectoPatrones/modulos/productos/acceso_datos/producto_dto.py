from datetime import datetime

class ProductoDTO:
    def __init__(self, id=None, nombre="", descripcion="", precio=0.0, categoria="", fecha_creacion=None):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.categoria = categoria
        self.fecha_creacion = fecha_creacion or datetime.now()

    def __str__(self):
        return f"ProductoDTO(id={self.id}, nombre='{self.nombre}', descripcion='{self.descripcion}', precio={self.precio}, categoria='{self.categoria}', fecha_creacion={self.fecha_creacion})" 