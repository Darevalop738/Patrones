-- Usar la base de datos comentarios_db
USE comentarios_db;

-- Crear tabla productos
CREATE TABLE IF NOT EXISTS productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    precio DECIMAL(10,2) NOT NULL CHECK (precio >= 0),
    categoria VARCHAR(100),
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insertar algunos productos de ejemplo
INSERT INTO productos (nombre, descripcion, precio, categoria) VALUES
('Laptop HP Pavilion', 'Laptop de 15 pulgadas con procesador Intel i5', 899.99, 'Electrónicos'),
('Mouse Inalámbrico', 'Mouse óptico inalámbrico con sensor de alta precisión', 29.99, 'Accesorios'),
('Teclado Mecánico', 'Teclado mecánico RGB con switches Cherry MX', 129.99, 'Accesorios'),
('Monitor 24"', 'Monitor LED de 24 pulgadas Full HD', 199.99, 'Electrónicos'),
('Auriculares Bluetooth', 'Auriculares inalámbricos con cancelación de ruido', 89.99, 'Audio'); 