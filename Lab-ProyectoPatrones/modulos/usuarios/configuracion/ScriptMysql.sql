-- Usar la base de datos comentarios_db
USE comentarios_db;

-- Crear tabla usuarios (con apellido incluido)
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    apellido VARCHAR(255) NOT NULL,
    rol ENUM('VENDEDOR', 'COMPRADOR', 'REVENDEDOR', 'DONADOR', 'ADMIN') NOT NULL,
    telefono VARCHAR(20),
    direccion TEXT,
    estado ENUM('ACTIVO', 'INACTIVO', 'SUSPENDIDO') DEFAULT 'ACTIVO',
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultimo_acceso TIMESTAMP NULL
);

-- Crear tabla historial_compras
CREATE TABLE historial_compras (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_email VARCHAR(255) NOT NULL,
    producto_id INT,
    cantidad INT NOT NULL,
    precio_unitario DECIMAL(10,2) NOT NULL,
    precio_total DECIMAL(10,2) NOT NULL,
    fecha_compra TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    estado ENUM('PENDIENTE', 'CONFIRMADO', 'ENVIADO', 'ENTREGADO', 'CANCELADO') DEFAULT 'PENDIENTE',
    FOREIGN KEY (usuario_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

-- Crear tabla historial_publicaciones
CREATE TABLE historial_publicaciones (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_email VARCHAR(255) NOT NULL,
    titulo VARCHAR(255) NOT NULL,
    descripcion TEXT,
    precio DECIMAL(10,2),
    categoria VARCHAR(100),
    estado ENUM('ACTIVA', 'VENDIDA', 'CANCELADA', 'PAUSA') DEFAULT 'ACTIVA',
    fecha_publicacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP NULL ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

-- Crear tabla perfil_usuarios
CREATE TABLE perfil_usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_email VARCHAR(255) NOT NULL UNIQUE,
    fecha_nacimiento DATE,
    genero ENUM('MASCULINO', 'FEMENINO', 'OTRO'),
    ciudad VARCHAR(100),
    pais VARCHAR(100),
    biografia TEXT,
    avatar_url VARCHAR(500),
    preferencias JSON,
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

-- Insertar usuarios de ejemplo (con apellido)
INSERT INTO usuarios (email, password_hash, nombre, apellido, rol, telefono, direccion) VALUES
('admin@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Administrador', 'Del Sistema', 'ADMIN', '3001234567', 'Calle 123, Ciudad'),
('vendedor1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Juan', 'Vendedor', 'VENDEDOR', '3001234568', 'Calle 456, Ciudad'),
('comprador1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'María', 'Compradora', 'COMPRADOR', '3001234569', 'Calle 789, Ciudad'),
('revendedor1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Carlos', 'Revendedor', 'REVENDEDOR', '3001234570', 'Calle 321, Ciudad'),
('donador1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Ana', 'Donadora', 'DONADOR', '3001234571', 'Calle 654, Ciudad');

-- Insertar historial de compras de ejemplo
INSERT INTO historial_compras (usuario_email, producto_id, cantidad, precio_unitario, precio_total, estado) VALUES
('comprador1@tienda.com', 1, 2, 29.99, 59.98, 'ENTREGADO'),
('comprador1@tienda.com', 3, 1, 129.99, 129.99, 'CONFIRMADO'),
('vendedor1@tienda.com', 2, 1, 89.99, 89.99, 'ENTREGADO');

-- Insertar historial de publicaciones de ejemplo
INSERT INTO historial_publicaciones (usuario_email, titulo, descripcion, precio, categoria, estado) VALUES
('vendedor1@tienda.com', 'Laptop HP Pavilion', 'Laptop de 15 pulgadas con procesador Intel i5', 899.99, 'Electrónicos', 'ACTIVA'),
('donador1@tienda.com', 'Ropa usada en buen estado', 'Lote de ropa usada para donación', 0.00, 'Ropa', 'ACTIVA'),
('revendedor1@tienda.com', 'Lote de camisetas', 'Lote de 50 camisetas para reventa', 299.99, 'Ropa', 'VENDIDA');

-- Insertar perfiles de ejemplo
INSERT INTO perfil_usuarios (usuario_email, fecha_nacimiento, genero, ciudad, pais, biografia) VALUES
('admin@tienda.com', '1985-01-15', 'MASCULINO', 'Bogotá', 'Colombia', 'Administrador del sistema'),
('vendedor1@tienda.com', '1990-05-20', 'MASCULINO', 'Medellín', 'Colombia', 'Vendedor profesional'),
('comprador1@tienda.com', '1988-12-10', 'FEMENINO', 'Cali', 'Colombia', 'Compradora frecuente'),
('revendedor1@tienda.com', '1992-08-25', 'MASCULINO', 'Barranquilla', 'Colombia', 'Revendedor de ropa'),
('donador1@tienda.com', '1987-03-30', 'FEMENINO', 'Cartagena', 'Colombia', 'Donadora de ropa usada');