from modulos.usuarios.acceso_datos.usuario_dao import UsuarioDAOMySQL

def obtener_fabrica():
    # Aquí podrías elegir entre MySQL o Postgres según config
    return UsuarioDAOMySQL() 