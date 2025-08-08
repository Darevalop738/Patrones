// =============================================================================
// FUNCIONES DE USUARIOS
// =============================================================================

function mostrarSubSeccion(modulo, subseccion) {
    document.querySelectorAll(`#${modulo} .sub-seccion`).forEach(s => s.style.display = "none");
    document.getElementById(`${modulo}-${subseccion}`).style.display = "block";

    // Cargar datos específicos si es necesario
    if (subseccion === 'perfil') {
        cargarPerfil();
    } else if (subseccion === 'historial') {
        mostrarHistorial('compras');
    }
}

document.getElementById("formRegistro").addEventListener("submit", async function(e) {
    e.preventDefault();
    const body = {
        email: document.getElementById("regEmail").value,
        password: document.getElementById("regPassword").value,
        nombre: document.getElementById("regNombre").value,
        rol: document.getElementById("regRol").value,
        telefono: document.getElementById("regTelefono").value,
        direccion: document.getElementById("regDireccion").value
    };
    
    try {
        const res = await fetch(API_BASE + USUARIOS_ENDPOINTS.registro, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        
        const result = await res.json();
        
        if (res.ok) {
            alert("Usuario registrado exitosamente");
            document.getElementById("formRegistro").reset();
        } else {
            alert(result.detail || "Error en el registro");
        }
    } catch (error) {
        alert("Error de conexión: " + error.message);
    }
});

async function listarUsuarios() {
    try {
        const res = await fetch(API_BASE + USUARIOS_ENDPOINTS.read_all);
        const data = await res.json();
        const container = document.getElementById("listaUsuarios");
        
        if (res.ok) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>Email</th>
                            <th>Nombre</th>
                            <th>Rol</th>
                            <th>Estado</th>
                            <th>Fecha Registro</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.usuarios.map(u => `
                            <tr>
                                <td>${u.email}</td>
                                <td>${u.nombre}</td>
                                <td>${u.rol}</td>
                                <td>${u.estado}</td>
                                <td>${new Date(u.fecha_registro).toLocaleDateString()}</td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        } else {
            container.innerHTML = `<p>Error: ${data.detail}</p>`;
        }
    } catch (error) {
        document.getElementById("listaUsuarios").innerHTML = `<p>Error de conexión: ${error.message}</p>`;
    }
}

async function cargarPerfil() {
    if (!usuarioActual) {
        document.getElementById("perfilUsuario").innerHTML = "<p>Debe iniciar sesión para ver su perfil</p>";
        return;
    }
    
    try {
        const res = await fetch(API_BASE + USUARIOS_ENDPOINTS.perfil.replace("{email}", usuarioActual.email));
        const data = await res.json();
        
        if (res.ok) {
            const perfil = data.perfil;
            document.getElementById("perfilUsuario").innerHTML = `
                <div class="perfil-info">
                    <h4>Información Personal</h4>
                    <p><strong>Email:</strong> ${perfil.email}</p>
                    <p><strong>Nombre:</strong> ${perfil.nombre}</p>
                    <p><strong>Rol:</strong> ${perfil.rol}</p>
                    <p><strong>Teléfono:</strong> ${perfil.telefono || 'No especificado'}</p>
                    <p><strong>Dirección:</strong> ${perfil.direccion || 'No especificada'}</p>
                    <p><strong>Estado:</strong> ${perfil.estado}</p>
                    <p><strong>Fecha de Registro:</strong> ${new Date(perfil.fecha_registro).toLocaleDateString()}</p>
                </div>
            `;
            document.getElementById("btnEditarPerfil").style.display = "block";
        }
    } catch (error) {
        document.getElementById("perfilUsuario").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

function editarPerfil() {
    document.getElementById("formEditarPerfil").style.display = "block";
    document.getElementById("btnEditarPerfil").style.display = "none";
    
    // Llenar el formulario con datos actuales
    document.getElementById("editNombre").value = usuarioActual.nombre;
    document.getElementById("editTelefono").value = usuarioActual.telefono || "";
    document.getElementById("editDireccion").value = usuarioActual.direccion || "";
}

function cancelarEdicion() {
    document.getElementById("formEditarPerfil").style.display = "none";
    document.getElementById("btnEditarPerfil").style.display = "block";
}

async function actualizarPerfil() {
    const body = {
        nombre: document.getElementById("editNombre").value,
        telefono: document.getElementById("editTelefono").value,
        direccion: document.getElementById("editDireccion").value
    };
    
    try {
        const res = await fetch(API_BASE + USUARIOS_ENDPOINTS.update.replace("{email}", usuarioActual.email), {
            method: "PUT",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        
        const result = await res.json();
        
        if (res.ok) {
            alert("Perfil actualizado correctamente");
            cancelarEdicion();
            cargarPerfil();
        } else {
            alert(result.detail || "Error al actualizar");
        }
    } catch (error) {
        alert("Error de conexión: " + error.message);
    }
}

async function mostrarHistorial(tipo) {
    if (!usuarioActual) return;
    
    // Actualizar botones activos
    document.querySelectorAll('.historial-tabs button').forEach(b => b.classList.remove('active'));
    // Encontrar el botón correcto para activar
    const activeButton = Array.from(document.querySelectorAll('.historial-tabs button')).find(b => b.textContent.toLowerCase().includes(tipo));
    if(activeButton) activeButton.classList.add('active');
    
    // Ocultar todos los contenidos
    document.querySelectorAll('.historial-content').forEach(c => c.style.display = 'none');
    
    if (tipo === 'compras') {
        document.getElementById('historialCompras').style.display = 'block';
        await cargarHistorialCompras();
    } else if (tipo === 'publicaciones') {
        document.getElementById('historialPublicaciones').style.display = 'block';
        await cargarHistorialPublicaciones();
    }
}

async function cargarHistorialCompras() {
    try {
        const res = await fetch(API_BASE + USUARIOS_ENDPOINTS.historial_compras.replace("{email}", usuarioActual.email));
        const data = await res.json();
        
        const container = document.getElementById('historialCompras');
        if (res.ok && data.historial_compras.length > 0) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>Producto</th>
                            <th>Cantidad</th>
                            <th>Precio Unitario</th>
                            <th>Total</th>
                            <th>Fecha</th>
                            <th>Estado</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.historial_compras.map(c => `
                            <tr>
                                <td>Producto #${c.producto_id}</td>
                                <td>${c.cantidad}</td>
                                <td>$${c.precio_unitario}</td>
                                <td>$${(c.cantidad * c.precio_unitario).toFixed(2)}</td>
                                <td>${new Date(c.fecha_compra).toLocaleDateString()}</td>
                                <td>${c.estado}</td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        } else {
            container.innerHTML = '<p>No hay compras registradas</p>';
        }
    } catch (error) {
        document.getElementById('historialCompras').innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

async function cargarHistorialPublicaciones() {
    try {
        const res = await fetch(API_BASE + USUARIOS_ENDPOINTS.historial_publicaciones.replace("{email}", usuarioActual.email));
        const data = await res.json();
        
        const container = document.getElementById('historialPublicaciones');
        if (res.ok && data.historial_publicaciones.length > 0) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>Título</th>
                            <th>Precio</th>
                            <th>Categoría</th>
                            <th>Estado</th>
                            <th>Fecha</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.historial_publicaciones.map(p => `
                            <tr>
                                <td>${p.titulo}</td>
                                <td>$${p.precio}</td>
                                <td>${p.categoria}</td>
                                <td>${p.estado}</td>
                                <td>${new Date(p.fecha_publicacion).toLocaleDateString()}</td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        } else {
            container.innerHTML = '<p>No hay publicaciones registradas</p>';
        }
    } catch (error) {
        document.getElementById('historialPublicaciones').innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

// Inicialización del módulo de usuarios
mostrarSubSeccion('usuarios', 'registro');

