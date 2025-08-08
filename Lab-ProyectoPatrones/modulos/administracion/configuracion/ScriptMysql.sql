-- Usar la base de datos comentarios_db
USE comentarios_db;

-- Crear tabla usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    rol ENUM('admin', 'vendedor', 'comprador', 'revendedor', 'donador') NOT NULL DEFAULT 'comprador',
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,
    telefono VARCHAR(20),
    direccion TEXT
);

-- Crear tabla publicaciones
CREATE TABLE IF NOT EXISTS publicaciones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    descripcion TEXT,
    usuario_id INT NOT NULL,
    categoria VARCHAR(100),
    precio DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    estado ENUM('pendiente', 'aprobada', 'rechazada', 'eliminada') DEFAULT 'pendiente',
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_moderacion TIMESTAMP NULL,
    moderador_id INT NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (moderador_id) REFERENCES usuarios(id)
);

-- Crear tabla categorias
CREATE TABLE IF NOT EXISTS categorias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    activa BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    padre_id INT NULL,
    FOREIGN KEY (padre_id) REFERENCES categorias(id)
);

-- Crear tabla estadisticas
CREATE TABLE IF NOT EXISTS estadisticas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(50) NOT NULL,
    valor DECIMAL(15,2) NOT NULL,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    periodo ENUM('diario', 'semanal', 'mensual', 'anual') NOT NULL,
    descripcion TEXT
);

-- Insertar datos de ejemplo
INSERT INTO usuarios (email, nombre, apellido, rol, telefono, direccion) VALUES
('admin@tienda.com', 'Admin', 'Sistema', 'admin', '123456789', 'Dirección Admin'),
('vendedor1@tienda.com', 'Juan', 'Pérez', 'vendedor', '987654321', 'Calle 123'),
('comprador1@tienda.com', 'María', 'García', 'comprador', '555555555', 'Avenida 456'),
('revendedor1@tienda.com', 'Carlos', 'López', 'revendedor', '111111111', 'Plaza 789'),
('donador1@tienda.com', 'Ana', 'Martínez', 'donador', '222222222', 'Callejón 321');

INSERT INTO categorias (nombre, descripcion) VALUES
('Ropa de Hombre', 'Categoría para ropa masculina'),
('Ropa de Mujer', 'Categoría para ropa femenina'),
('Calzado', 'Zapatos y zapatillas'),
('Accesorios', 'Bolsos, cinturones, etc.'),
('Deportes', 'Ropa deportiva');

INSERT INTO publicaciones (titulo, descripcion, usuario_id, categoria, precio, estado) VALUES
('Camisa de vestir', 'Camisa formal para hombre', 2, 'Ropa de Hombre', 25.00, 'aprobada'),
('Vestido de fiesta', 'Vestido elegante para eventos', 2, 'Ropa de Mujer', 45.00, 'pendiente'),
('Zapatillas deportivas', 'Zapatillas para running', 3, 'Calzado', 35.00, 'aprobada');

INSERT INTO estadisticas (tipo, valor, periodo, descripcion) VALUES
('ventas_diarias', 1250.50, 'diario', 'Ventas del día'),
('usuarios_nuevos', 15, 'semanal', 'Usuarios registrados esta semana'),
('publicaciones_pendientes', 8, 'diario', 'Publicaciones esperando moderación'); 