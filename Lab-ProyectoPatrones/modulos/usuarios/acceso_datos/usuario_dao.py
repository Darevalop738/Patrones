import hashlib
from modulos.usuarios.acceso_datos.usuario_dto import UsuarioDTO, HistorialCompraDTO, HistorialPublicacionDTO, PerfilUsuarioDTO, RolUsuario, EstadoUsuario
from modulos.comentarios.acceso_datos.conexion import ConexionDB

class UsuarioDAOMySQL:
    def _hash_password(self, password):
        """Encriptar contraseña usando SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()

    # ===== USUARIOS =====
    def guardar_usuario(self, usuario_dto):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            sql = """INSERT INTO usuarios (email, password_hash, nombre, apellido, rol, telefono, direccion, estado) 
                     VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
            password_hash = self._hash_password(usuario_dto.password)
            rol_value = (usuario_dto.rol.value if hasattr(usuario_dto.rol, "value") else usuario_dto.rol)
            estado_value = (usuario_dto.estado.value if hasattr(usuario_dto.estado, "value") else usuario_dto.estado)
            # Normalizar a mayúsculas para coincidir con ENUM de la BD
            rol_db = str(rol_value).upper() if rol_value else None
            estado_db_candidate = str(estado_value).upper() if estado_value else "ACTIVO"
            estado_db = estado_db_candidate if estado_db_candidate in {"ACTIVO", "INACTIVO", "SUSPENDIDO"} else "ACTIVO"
            cursor.execute(sql, (usuario_dto.email, password_hash, usuario_dto.nombre, 
                               usuario_dto.apellido, rol_db, usuario_dto.telefono, usuario_dto.direccion,
                               estado_db))
        conn.commit()

    def obtener_usuarios_todos(self):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, email, nombre, apellido, rol, estado, fecha_registro, telefono, direccion FROM usuarios")
            rows = cursor.fetchall()
        usuarios = []
        for row in rows:
            rol_value = str(row[4]).lower() if row[4] is not None else None
            estado_value = str(row[5]).lower() if row[5] is not None else None
            usuarios.append(UsuarioDTO(
                id=row[0], email=row[1], nombre=row[2], apellido=row[3],
                rol=RolUsuario(rol_value) if rol_value else None,
                estado=EstadoUsuario(estado_value) if estado_value else None,
                fecha_registro=row[6],
                telefono=row[7], direccion=row[8]
            ))
        return usuarios

    def obtener_usuario_por_id(self, id):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, email, nombre, apellido, rol, estado, fecha_registro, telefono, direccion FROM usuarios WHERE id = %s", (id,))
            row = cursor.fetchone()
        if row:
            rol_value = str(row[4]).lower() if row[4] is not None else None
            estado_value = str(row[5]).lower() if row[5] is not None else None
            return UsuarioDTO(id=row[0], email=row[1], nombre=row[2], apellido=row[3], 
                            rol=RolUsuario(rol_value) if rol_value else None,
                            estado=EstadoUsuario(estado_value) if estado_value else None, fecha_registro=row[6],
                            telefono=row[7], direccion=row[8])
        return None

    def obtener_usuario_por_email(self, email):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, email, password_hash, nombre, apellido, rol, estado, fecha_registro, telefono, direccion FROM usuarios WHERE email = %s", (email,))
            row = cursor.fetchone()
        if row:
            rol_value = str(row[5]).lower() if row[5] is not None else None
            estado_value = str(row[6]).lower() if row[6] is not None else None
            return UsuarioDTO(id=row[0], email=row[1], password=row[2], nombre=row[3], apellido=row[4], 
                            rol=RolUsuario(rol_value) if rol_value else None,
                            estado=EstadoUsuario(estado_value) if estado_value else None, fecha_registro=row[7],
                            telefono=row[8], direccion=row[9])
        return None

    def autenticar_usuario(self, email, password):
        """Autenticar usuario con email y password"""
        usuario = self.obtener_usuario_por_email(email)
        if usuario and usuario.password == self._hash_password(password):
            return usuario
        return None

    def actualizar_usuario(self, usuario_dto):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            sql = """UPDATE usuarios SET email = %s, nombre = %s, apellido = %s, rol = %s, 
                     estado = %s, telefono = %s, direccion = %s WHERE id = %s"""
            rol_value = (usuario_dto.rol.value if hasattr(usuario_dto.rol, "value") else usuario_dto.rol)
            estado_value = (usuario_dto.estado.value if hasattr(usuario_dto.estado, "value") else usuario_dto.estado)
            rol_db = str(rol_value).upper() if rol_value else None
            estado_db = str(estado_value).upper() if estado_value else None
            cursor.execute(sql, (usuario_dto.email, usuario_dto.nombre, usuario_dto.apellido,
                               rol_db, estado_db, usuario_dto.telefono,
                               usuario_dto.direccion, usuario_dto.id))
        conn.commit()

    def cambiar_password(self, usuario_id, nueva_password):
        """Cambiar contraseña de usuario"""
        password_hash = self._hash_password(nueva_password)
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("UPDATE usuarios SET password_hash = %s WHERE id = %s", (password_hash, usuario_id))
        conn.commit()

    def eliminar_usuario(self, id):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM usuarios WHERE id = %s", (id,))
        conn.commit()

    # ====== MÉTODOS DE COMPATIBILIDAD CON EL SERVICIO ======
    def obtener_por_email(self, email):
        return self.obtener_usuario_por_email(email)

    def guardar(self, usuario_dto):
        return self.guardar_usuario(usuario_dto)

    def autenticar(self, email, password_hash):
        """Autenticar usando password ya hasheado (compatibilidad con servicio)."""
        usuario = self.obtener_usuario_por_email(email)
        if usuario and usuario.password == password_hash:
            return usuario
        return None

    def obtener_todos(self):
        return self.obtener_usuarios_todos()

    def actualizar(self, usuario_dto):
        return self.actualizar_usuario(usuario_dto)

    def obtener_historial_compras(self, email):
        usuario = self.obtener_usuario_por_email(email)
        if not usuario:
            return []
        return self.obtener_historial_compras_usuario(usuario.id)

    def obtener_historial_publicaciones(self, email):
        usuario = self.obtener_usuario_por_email(email)
        if not usuario:
            return []
        return self.obtener_historial_publicaciones_usuario(usuario.id)

    # ===== HISTORIAL DE COMPRAS =====
    def guardar_historial_compra(self, historial_dto):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            sql = "INSERT INTO historial_compras (usuario_id, producto_id, cantidad, precio_unitario, fecha_compra, estado) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (historial_dto.usuario_id, historial_dto.producto_id, historial_dto.cantidad,
                               historial_dto.precio_unitario, historial_dto.fecha_compra, historial_dto.estado))
        conn.commit()

    def obtener_historial_compras_usuario(self, usuario_id):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, usuario_id, producto_id, cantidad, precio_unitario, fecha_compra, estado FROM historial_compras WHERE usuario_id = %s ORDER BY fecha_compra DESC", (usuario_id,))
            rows = cursor.fetchall()
        return [HistorialCompraDTO(id=row[0], usuario_id=row[1], producto_id=row[2], cantidad=row[3],
                                  precio_unitario=row[4], fecha_compra=row[5], estado=row[6]) for row in rows]

    # ===== HISTORIAL DE PUBLICACIONES =====
    def guardar_historial_publicacion(self, historial_dto):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            sql = "INSERT INTO historial_publicaciones (usuario_id, titulo, descripcion, precio, categoria, fecha_publicacion, estado) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (historial_dto.usuario_id, historial_dto.titulo, historial_dto.descripcion,
                               historial_dto.precio, historial_dto.categoria, historial_dto.fecha_publicacion,
                               historial_dto.estado))
        conn.commit()

    def obtener_historial_publicaciones_usuario(self, usuario_id):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, usuario_id, titulo, descripcion, precio, categoria, fecha_publicacion, estado FROM historial_publicaciones WHERE usuario_id = %s ORDER BY fecha_publicacion DESC", (usuario_id,))
            rows = cursor.fetchall()
        return [HistorialPublicacionDTO(id=row[0], usuario_id=row[1], titulo=row[2], descripcion=row[3],
                                       precio=row[4], categoria=row[5], fecha_publicacion=row[6], estado=row[7]) for row in rows]

    # ===== PERFIL DE USUARIO =====
    def guardar_perfil_usuario(self, perfil_dto):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            sql = "INSERT INTO perfiles_usuarios (usuario_id, foto_perfil, biografia, preferencias, redes_sociales, fecha_actualizacion) VALUES (%s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (perfil_dto.usuario_id, perfil_dto.foto_perfil, perfil_dto.biografia,
                               perfil_dto.preferencias, perfil_dto.redes_sociales, perfil_dto.fecha_actualizacion))
        conn.commit()

    def obtener_perfil_usuario(self, usuario_id):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, usuario_id, foto_perfil, biografia, preferencias, redes_sociales, fecha_actualizacion FROM perfiles_usuarios WHERE usuario_id = %s", (usuario_id,))
            row = cursor.fetchone()
        if row:
            return PerfilUsuarioDTO(id=row[0], usuario_id=row[1], foto_perfil=row[2], biografia=row[3],
                                   preferencias=row[4], redes_sociales=row[5], fecha_actualizacion=row[6])
        return None

    def actualizar_perfil_usuario(self, perfil_dto):
        conn = ConexionDB().obtener_conexion()
        with conn.cursor() as cursor:
            sql = "UPDATE perfiles_usuarios SET foto_perfil = %s, biografia = %s, preferencias = %s, redes_sociales = %s, fecha_actualizacion = %s WHERE usuario_id = %s"
            cursor.execute(sql, (perfil_dto.foto_perfil, perfil_dto.biografia, perfil_dto.preferencias,
                               perfil_dto.redes_sociales, perfil_dto.fecha_actualizacion, perfil_dto.usuario_id))
        conn.commit() 