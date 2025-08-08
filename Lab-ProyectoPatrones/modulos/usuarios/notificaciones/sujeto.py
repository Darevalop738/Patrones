from modulos.usuarios.acceso_datos.usuario_dto import UsuarioDTO

class UsuarioSubject:
    def __init__(self):
        self._observadores = []
    
    def agregar_observador(self, observador):
        self._observadores.append(observador)
    
    def eliminar_observador(self, observador):
        if observador in self._observadores:
            self._observadores.remove(observador)
    
    def notificar_registro(self, usuario: UsuarioDTO):
        """Notificar cuando se registra un nuevo usuario"""
        for observador in self._observadores:
            observador.actualizar(usuario, "registro")
    
    def notificar_actualizacion(self, usuario: UsuarioDTO):
        """Notificar cuando se actualiza un usuario"""
        for observador in self._observadores:
            observador.actualizar(usuario, "actualizacion")
    
    def notificar_eliminacion(self, usuario: UsuarioDTO):
        """Notificar cuando se elimina un usuario"""
        for observador in self._observadores:
            observador.actualizar(usuario, "eliminacion")
    
    def notificar_cambio_password(self, usuario: UsuarioDTO):
        """Notificar cuando se cambia la contraseña"""
        for observador in self._observadores:
            observador.actualizar(usuario, "cambio_password") 