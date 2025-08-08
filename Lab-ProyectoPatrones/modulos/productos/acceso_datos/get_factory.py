from modulos.productos.acceso_datos.producto_dao import ProductoDAOMySQL

def obtener_fabrica():
    # Aquí podrías elegir entre MySQL o Postgres según config
    return ProductoDAOMySQL() 