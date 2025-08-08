from modulos.administracion.acceso_datos.administracion_dto import UsuarioDTO, PublicacionDTO, CategoriaDTO, EstadisticaDTO, RolUsuario, EstadoPublicacion
from modulos.comentarios.acceso_datos.conexion import ConexionDB

class AdministracionDAOMySQL:
    # ===== USUARIOS =====
    def guardar_usuario(self, usuario_dto):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = """INSERT INTO usuarios (email, nombre, apellido, rol, fecha_registro, activo, telefono, direccion) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (usuario_dto.email, usuario_dto.nombre, usuario_dto.apellido, 
                                   usuario_dto.rol.value, usuario_dto.fecha_registro, usuario_dto.activo,
                                   usuario_dto.telefono, usuario_dto.direccion))
            conn.commit()

    def obtener_usuarios_todos(self):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, email, nombre, apellido, rol, fecha_registro, activo, telefono, direccion FROM usuarios")
                rows = cursor.fetchall()
            return [UsuarioDTO(id=row[0], email=row[1], nombre=row[2], apellido=row[3], 
                              rol=RolUsuario(row[4]), fecha_registro=row[5], activo=row[6],
                              telefono=row[7], direccion=row[8]) for row in rows]

    def obtener_usuario_por_id(self, id):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, email, nombre, apellido, rol, fecha_registro, activo, telefono, direccion FROM usuarios WHERE id = %s", (id,))
                row = cursor.fetchone()
            if row:
                return UsuarioDTO(id=row[0], email=row[1], nombre=row[2], apellido=row[3], 
                                rol=RolUsuario(row[4]), fecha_registro=row[5], activo=row[6],
                                telefono=row[7], direccion=row[8])
            return None

    def actualizar_usuario(self, usuario_dto):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = """UPDATE usuarios SET email = %s, nombre = %s, apellido = %s, rol = %s, 
                         activo = %s, telefono = %s, direccion = %s WHERE id = %s"""
                cursor.execute(sql, (usuario_dto.email, usuario_dto.nombre, usuario_dto.apellido,
                                   usuario_dto.rol.value, usuario_dto.activo, usuario_dto.telefono,
                                   usuario_dto.direccion, usuario_dto.id))
            conn.commit()

    def eliminar_usuario(self, id):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("DELETE FROM usuarios WHERE id = %s", (id,))
            conn.commit()

    # ===== PUBLICACIONES =====
    def guardar_publicacion(self, publicacion_dto):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = """INSERT INTO publicaciones (titulo, descripcion, usuario_id, categoria, precio, estado, fecha_creacion) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (publicacion_dto.titulo, publicacion_dto.descripcion, 
                                   publicacion_dto.usuario_id, publicacion_dto.categoria,
                                   publicacion_dto.precio, publicacion_dto.estado.value, 
                                   publicacion_dto.fecha_creacion))
            conn.commit()

    def obtener_publicaciones_todas(self):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, titulo, descripcion, usuario_id, categoria, precio, estado, fecha_creacion, fecha_moderacion, moderador_id FROM publicaciones")
                rows = cursor.fetchall()
            return [PublicacionDTO(id=row[0], titulo=row[1], descripcion=row[2], usuario_id=row[3],
                                  categoria=row[4], precio=row[5], estado=EstadoPublicacion(row[6]),
                                  fecha_creacion=row[7], fecha_moderacion=row[8], moderador_id=row[9]) for row in rows]

    def obtener_publicacion_por_id(self, id):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, titulo, descripcion, usuario_id, categoria, precio, estado, fecha_creacion, fecha_moderacion, moderador_id FROM publicaciones WHERE id = %s", (id,))
                row = cursor.fetchone()
            if row:
                return PublicacionDTO(id=row[0], titulo=row[1], descripcion=row[2], usuario_id=row[3],
                                    categoria=row[4], precio=row[5], estado=EstadoPublicacion(row[6]),
                                    fecha_creacion=row[7], fecha_moderacion=row[8], moderador_id=row[9])
            return None

    def actualizar_publicacion(self, publicacion_dto):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = """UPDATE publicaciones SET titulo = %s, descripcion = %s, categoria = %s, 
                         precio = %s, estado = %s, fecha_moderacion = %s, moderador_id = %s WHERE id = %s"""
                cursor.execute(sql, (publicacion_dto.titulo, publicacion_dto.descripcion, 
                                   publicacion_dto.categoria, publicacion_dto.precio,
                                   publicacion_dto.estado.value, publicacion_dto.fecha_moderacion,
                                   publicacion_dto.moderador_id, publicacion_dto.id))
            conn.commit()

    def eliminar_publicacion(self, id):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("DELETE FROM publicaciones WHERE id = %s", (id,))
            conn.commit()

    # ===== CATEGORÍAS =====
    def guardar_categoria(self, categoria_dto):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = "INSERT INTO categorias (nombre, descripcion, activa, fecha_creacion, padre_id) VALUES (%s, %s, %s, %s, %s)"
                cursor.execute(sql, (categoria_dto.nombre, categoria_dto.descripcion, categoria_dto.activa,
                                   categoria_dto.fecha_creacion, categoria_dto.padre_id))
            conn.commit()

    def obtener_categorias_todas(self):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, nombre, descripcion, activa, fecha_creacion, padre_id FROM categorias")
                rows = cursor.fetchall()
            return [CategoriaDTO(id=row[0], nombre=row[1], descripcion=row[2], activa=row[3],
                                fecha_creacion=row[4], padre_id=row[5]) for row in rows]

    def actualizar_categoria(self, categoria_dto):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = "UPDATE categorias SET nombre = %s, descripcion = %s, activa = %s, padre_id = %s WHERE id = %s"
                cursor.execute(sql, (categoria_dto.nombre, categoria_dto.descripcion, categoria_dto.activa,
                                   categoria_dto.padre_id, categoria_dto.id))
            conn.commit()

    def eliminar_categoria(self, id):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("DELETE FROM categorias WHERE id = %s", (id,))
            conn.commit()

    # ===== ESTADÍSTICAS =====
    def guardar_estadistica(self, estadistica_dto):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = "INSERT INTO estadisticas (tipo, valor, fecha, periodo, descripcion) VALUES (%s, %s, %s, %s, %s)"
                cursor.execute(sql, (estadistica_dto.tipo, estadistica_dto.valor, estadistica_dto.fecha,
                                   estadistica_dto.periodo, estadistica_dto.descripcion))
            conn.commit()

    def obtener_estadisticas_por_tipo(self, tipo):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, tipo, valor, fecha, periodo, descripcion FROM estadisticas WHERE tipo = %s ORDER BY fecha DESC", (tipo,))
                rows = cursor.fetchall()
            return [EstadisticaDTO(id=row[0], tipo=row[1], valor=row[2], fecha=row[3],
                                  periodo=row[4], descripcion=row[5]) for row in rows]

    def obtener_estadisticas_por_periodo(self, periodo):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT id, tipo, valor, fecha, periodo, descripcion FROM estadisticas WHERE periodo = %s ORDER BY fecha DESC", (periodo,))
                rows = cursor.fetchall()
            return [EstadisticaDTO(id=row[0], tipo=row[1], valor=row[2], fecha=row[3],
                                  periodo=row[4], descripcion=row[5]) for row in rows]

    def obtener_estadisticas_filtradas(self, tipo, periodo):
        with ConexionDB().obtener_conexion() as conn:
            with conn.cursor() as cursor:
                sql = "SELECT id, tipo, valor, fecha, periodo, descripcion FROM estadisticas WHERE tipo = %s"
                params = [tipo]

                if periodo == 'dia':
                    sql += " AND DATE(fecha) = CURDATE()"
                elif periodo == 'semana':
                    sql += " AND fecha >= CURDATE() - INTERVAL 7 DAY"
                elif periodo == 'mes':
                    sql += " AND fecha >= CURDATE() - INTERVAL 1 MONTH"
                elif periodo == 'año':
                    sql += " AND fecha >= CURDATE() - INTERVAL 1 YEAR"
                
                sql += " ORDER BY fecha DESC"
                
                cursor.execute(sql, tuple(params))
                rows = cursor.fetchall()
            return [EstadisticaDTO(id=row[0], tipo=row[1], valor=row[2], fecha=row[3],
                                  periodo=row[4], descripcion=row[5]) for row in rows] 