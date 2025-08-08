class AdministracionSubject:
    def __init__(self):
        self.observadores = []

    def agregar_observador(self, observador):
        self.observadores.append(observador)

    def notificar_usuario(self, usuario):
        for observador in self.observadores:
            observador.actualizar_usuario(usuario)

    def notificar_publicacion(self, publicacion):
        for observador in self.observadores:
            observador.actualizar_publicacion(publicacion)

    def notificar_moderacion(self, publicacion):
        for observador in self.observadores:
            observador.actualizar_moderacion(publicacion) 