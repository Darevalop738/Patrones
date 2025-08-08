// =============================================================================
// FUNCIONES DE REVENTA
// =============================================================================

function mostrarSubSeccion(modulo, subseccion) {
    document.querySelectorAll(`#${modulo} .sub-seccion`).forEach(s => s.style.display = "none");
    document.getElementById(`${modulo}-${subseccion}`).style.display = "block";

    // Cargar datos específicos si es necesario
    if (subseccion === 'lotes') {
        listarLotes();
    } else if (subseccion === 'inventario') {
        cargarInventario();
    } else if (subseccion === 'pedidos') {
        cargarPedidos();
    } else if (subseccion === 'ventas') {
        cargarVentas();
    } else if (subseccion === 'estadisticas-reventa') {
        cargarEstadisticasReventa();
    }
}

async function listarLotes() {
    try {
        const res = await fetch(API_BASE + REVENTA_ENDPOINTS.lotes);
        const data = await res.json();
        
        const container = document.getElementById("listaLotes");
        if (res.ok) {
            container.innerHTML = data.lotes.map(lote => `
                <div class="lote-card">
                    <div class="lote-header">
                        <span class="lote-titulo">${lote.nombre}</span>
                        <span class="lote-precio">$${lote.precio_lote}</span>
                    </div>
                    <div class="lote-info">
                        <p><strong>Descripción:</strong> ${lote.descripcion}</p>
                        <p><strong>Cantidad:</strong> ${lote.cantidad_piezas} piezas</p>
                        <p><strong>Categoría:</strong> ${lote.categoria}</p>
                        <p><strong>Estado:</strong> ${lote.estado}</p>
                        <p><strong>Revendedor:</strong> ${lote.revendedor_email}</p>
                    </div>
                    <div class="lote-actions">
                        <button onclick="comprarLote(${lote.id})">Comprar</button>
                        <button onclick="agregarAInventario(${lote.id})">Agregar a Inventario</button>
                    </div>
                </div>
            `).join('');
        }
    } catch (error) {
        document.getElementById("listaLotes").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

function mostrarCrearLote() {
    document.getElementById("formCrearLote").style.display = "block";
}

function cancelarCrearLote() {
    document.getElementById("formCrearLote").style.display = "none";
    document.getElementById("formLote").reset();
}

document.getElementById("formLote").addEventListener("submit", async function(e) {
    e.preventDefault();
    
    if (!usuarioActual) {
        alert("Debe iniciar sesión");
        return;
    }
    
    const body = {
        nombre: document.getElementById("nombreLote").value,
        descripcion: document.getElementById("descripcionLote").value,
        cantidad_piezas: parseInt(document.getElementById("cantidadPiezas").value),
        precio_lote: parseFloat(document.getElementById("precioLote").value),
        categoria: document.getElementById("categoriaLote").value,
        revendedor_email: usuarioActual.email
    };
    
    try {
        const res = await fetch(API_BASE + REVENTA_ENDPOINTS.lotes, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        
        const result = await res.json();
        
        if (res.ok) {
            alert("Lote creado correctamente");
            cancelarCrearLote();
            listarLotes();
        } else {
            alert(result.detail || "Error al crear lote");
        }
    } catch (error) {
        alert("Error: " + error.message);
    }
});

async function cargarInventario() {
    if (!usuarioActual) {
        alert("Debe iniciar sesión");
        return;
    }
    
    try {
        const res = await fetch(API_BASE + REVENTA_ENDPOINTS.inventario_revendedor.replace("{revendedor_email}", usuarioActual.email));
        const data = await res.json();
        
        const container = document.getElementById("tablaInventario");
        if (res.ok && data.inventario.length > 0) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>Lote</th>
                            <th>Cantidad Disponible</th>
                            <th>Precio Venta</th>
                            <th>Fecha Ingreso</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.inventario.map(item => `
                            <tr>
                                <td>${item.lote_nombre}</td>
                                <td>${item.cantidad_disponible}</td>
                                <td>$${item.precio_venta}</td>
                                <td>${new Date(item.fecha_ingreso).toLocaleDateString()}</td>
                                <td>
                                    <button onclick="editarInventario(${item.id})">Editar</button>
                                </td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        } else {
            container.innerHTML = '<p>No hay items en el inventario</p>';
        }
    } catch (error) {
        document.getElementById("tablaInventario").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

async function cargarPedidos() {
    if (!usuarioActual) {
        alert("Debe iniciar sesión");
        return;
    }
    
    try {
        const res = await fetch(API_BASE + REVENTA_ENDPOINTS.pedidos_revendedor.replace("{revendedor_email}", usuarioActual.email));
        const data = await res.json();
        
        const container = document.getElementById("tablaPedidos");
        if (res.ok && data.pedidos.length > 0) {
            container.innerHTML = `
                <table class="tabla-datos">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Lote</th>
                            <th>Cantidad</th>
                            <th>Precio Total</th>
                            <th>Estado</th>
                            <th>Fecha</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${data.pedidos.map(pedido => `
                            <tr>
                                <td>${pedido.id}</td>
                                <td>${pedido.lote_nombre}</td>
                                <td>${pedido.cantidad_solicitada}</td>
                                <td>$${pedido.precio_total}</td>
                                <td>${pedido.estado}</td>
                                <td>${new Date(pedido.fecha_pedido).toLocaleDateString()}</td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `;
        } else {
            container.innerHTML = '<p>No hay pedidos registrados</p>';
        }
    } catch (error) {
        document.getElementById("tablaPedidos").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

async function cargarEstadisticasReventa() {
    if (!usuarioActual) {
        alert("Debe iniciar sesión");
        return;
    }
    
    try {
        const res = await fetch(API_BASE + REVENTA_ENDPOINTS.estadisticas.replace("{revendedor_email}", usuarioActual.email));
        const data = await res.json();
        
        const container = document.getElementById("estadisticasReventa");
        if (res.ok) {
            const stats = data.estadisticas;
            container.innerHTML = `
                <div class="dashboard-stats">
                    <div class="stat-card">
                        <h4>Items en Inventario</h4>
                        <span>${stats.total_items_inventario}</span>
                    </div>
                    <div class="stat-card">
                        <h4>Total Pedidos</h4>
                        <span>${stats.total_pedidos}</span>
                    </div>
                    <div class="stat-card">
                        <h4>Pedidos Pendientes</h4>
                        <span>${stats.pedidos_pendientes}</span>
                    </div>
                    <div class="stat-card">
                        <h4>Total Ventas</h4>
                        <span>$${stats.total_ventas}</span>
                    </div>
                    <div class="stat-card">
                        <h4>Cantidad Ventas</h4>
                        <span>${stats.cantidad_ventas}</span>
                    </div>
                    <div class="stat-card">
                        <h4>Promedio por Venta</h4>
                        <span>$${stats.promedio_venta.toFixed(2)}</span>
                    </div>
                </div>
            `;
        }
    } catch (error) {
        document.getElementById("estadisticasReventa").innerHTML = `<p>Error: ${error.message}</p>`;
    }
}

// Inicialización del módulo
mostrarSubSeccion('reventa', 'lotes');

