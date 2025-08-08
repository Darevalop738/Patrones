from modulos.administracion.acceso_datos.administracion_dao import AdministracionDAOMySQL

def obtener_fabrica():
    # Aquí podrías elegir entre MySQL o Postgres según config
    return AdministracionDAOMySQL() 