// =============================================================================
// FUNCIONES DE ADMINISTRACIÓN
// =============================================================================

function mostrarSubSeccion(modulo, subseccion) {
    document.querySelectorAll(`#${modulo} .sub-seccion`).forEach(s => s.style.display = "none");
    document.getElementById(`${modulo}-${subseccion}`).style.display = "block";

    // Cargar datos específicos si es necesario
    if (subseccion === 'dashboard') {
        cargarDashboard();
    } else if (subseccion === 'usuarios-admin') {
        listarUsuariosAdmin();
    } else if (subseccion === 'publicaciones') {
        listarPublicaciones();
    } else if (subseccion === 'categorias') {
        listarCategorias();
    }
}

async function cargarDashboard() {
    try {
        const res = await fetch(API_BASE + ADMIN_ENDPOINTS.dashboard);
        const data = await res.json();
        
        if (res.ok) {
            const resumen = data.resumen; // Cambiado de 'dashboard' a 'resumen'
            document.getElementById("totalUsuarios").textContent = resumen.total_usuarios;
            document.getElementById("publicacionesActivas").textContent = resumen.total_publicaciones; // Ajustado a la data real
            document.getElementById("ventasMes").textContent = `$0`; // Dato no disponible, se deja en 0
            document.getElementById("usuariosActivos").textContent = resumen.usuarios_activos;
        }
    } catch (error) {
        alert("Error al cargar dashboard: " + error.message);
    }
}

async function listarUsuariosAdmin() {
    try {
        const res = await fetch(API_BASE + ADMIN_ENDPOINTS.usuarios);
        const data = await res.json();
        
        const container = document.getElementById("tablaUsuariosAdmin");
        if (res.ok) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Email</th>
                            <th>Nombre</th>
                            <th>Rol</th>
                            <th>Estado</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.usuarios.map(u => `
                            <tr>
                                <td>${u.id}</td>
                                <td>${u.email}</td>
                                <td>${u.nombre}</td>
                                <td>${u.rol}</td>
                                <td>${u.estado}</td>
                                <td>
                                    <button onclick="editarUsuarioAdmin(${u.id})">Editar</button>
                                    <button onclick="eliminarUsuarioAdmin(${u.id})">Eliminar</button>
                                </td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        }
    } catch (error) {
        document.getElementById("tablaUsuariosAdmin").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

async function listarPublicaciones() {
    try {
        const res = await fetch(API_BASE + ADMIN_ENDPOINTS.publicaciones);
        const data = await res.json();
        
        const container = document.getElementById("tablaPublicaciones");
        if (res.ok) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Título</th>
                            <th>Usuario</th>
                            <th>Estado</th>
                            <th>Fecha</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.publicaciones.map(p => `
                            <tr>
                                <td>${p.id}</td>
                                <td>${p.titulo}</td>
                                <td>${p.usuario_email}</td>
                                <td>${p.estado}</td>
                                <td>${new Date(p.fecha_creacion).toLocaleDateString()}</td>
                                <td>
                                    <button onclick="moderarPublicacion(${p.id}, 'APROBADA')">Aprobar</button>
                                    <button onclick="moderarPublicacion(${p.id}, 'RECHAZADA')">Rechazar</button>
                                </td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        }
    } catch (error) {
        document.getElementById("tablaPublicaciones").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

async function moderarPublicacion(id, nuevoEstado) {
    try {
        const res = await fetch(API_BASE + ADMIN_ENDPOINTS.moderar_publicacion.replace("{id}", id), {
            method: "PUT",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({estado: nuevoEstado})
        });
        
        const result = await res.json();
        
        if (res.ok) {
            alert(`Publicación ${nuevoEstado.toLowerCase()}`);
            listarPublicaciones();
        } else {
            alert(result.detail || "Error en la moderación");
        }
    } catch (error) {
        alert("Error: " + error.message);
    }
}

document.getElementById("formCategoria").addEventListener("submit", async function(e) {
    e.preventDefault();
    const body = {
        nombre: document.getElementById("nombreCategoria").value,
        descripcion: document.getElementById("descripcionCategoria").value
    };
    
    try {
        const res = await fetch(API_BASE + ADMIN_ENDPOINTS.categorias, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        
        const result = await res.json();
        
        if (res.ok) {
            alert("Categoría creada");
            document.getElementById("formCategoria").reset();
            listarCategorias();
        } else {
            alert(result.detail || "Error al crear categoría");
        }
    } catch (error) {
        alert("Error: " + error.message);
    }
});

async function listarCategorias() {
    try {
        const res = await fetch(API_BASE + ADMIN_ENDPOINTS.categorias);
        const data = await res.json();
        
        const container = document.getElementById("listaCategorias");
        if (res.ok) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Nombre</th>
                            <th>Descripción</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.categorias.map(c => `
                            <tr>
                                <td>${c.id}</td>
                                <td>${c.nombre}</td>
                                <td>${c.descripcion}</td>
                                <td>
                                    <button onclick="eliminarCategoria(${c.id})">Eliminar</button>
                                </td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        }
    } catch (error) {
        document.getElementById("listaCategorias").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

async function generarEstadisticas() {
    const tipo = document.getElementById("tipoEstadistica").value;
    const periodo = document.getElementById("periodoEstadistica").value;
    
    try {
        // Construir la URL con query parameters
        const url = new URL(API_BASE + ADMIN_ENDPOINTS.estadisticas);
        url.searchParams.append('tipo', tipo);
        url.searchParams.append('periodo', periodo);

        const res = await fetch(url);
        const data = await res.json();
        
        const container = document.getElementById("resultadosEstadisticas");
        if (res.ok) {
            container.innerHTML = `
                <div class="estadisticas-resultado">
                    <h4>Estadísticas de ${tipo} - ${periodo}</h4>
                    <pre>${JSON.stringify(data, null, 2)}</pre>
                </div>
            `;
        } else {
            container.innerHTML = `<p class="error">Error: ${data.detail || 'No se pudieron cargar las estadísticas.'}</p>`;
        }
    } catch (error) {
        document.getElementById("resultadosEstadisticas").innerHTML = `<p class="error">Error de conexión: ${error.message}</p>`;
    }
}

// Inicialización del módulo
mostrarSubSeccion('administracion', 'dashboard');

