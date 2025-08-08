// =============================================================================
// FUNCIONES DE PRODUCTOS
// =============================================================================

function mostrarSubSeccion(modulo, subseccion) {
    document.querySelectorAll(`#${modulo} .sub-seccion`).forEach(s => s.style.display = "none");
    document.getElementById(`${modulo}-${subseccion}`).style.display = "block";
}

async function listarProductos() {
    try {
        const res = await fetch(API_BASE + PRODUCTOS_ENDPOINTS.read_all);
        if (!res.ok) throw new Error('Error al cargar productos');
        const data = await res.json();
        const lista = document.getElementById("listaProductos");
        lista.innerHTML = "";
        data.forEach(p => {
            const item = document.createElement("li");
            item.textContent = `ID: ${p.id} - ${p.nombre} - $${p.precio} - ${p.categoria}`;
            lista.appendChild(item);
        });
    } catch (error) {
        console.error("Error listando productos:", error);
    }
}

document.getElementById("formProducto").addEventListener("submit", async function(e) {
    e.preventDefault();
    const body = {
        nombre: document.getElementById("nombre").value,
        descripcion: document.getElementById("descripcion").value,
        precio: parseFloat(document.getElementById("precio").value),
        categoria: document.getElementById("categoria").value
    };
    try {
        await fetch(API_BASE + PRODUCTOS_ENDPOINTS.create, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        alert("Producto creado.");
        listarProductos();
        mostrarSubSeccion('productos', 'lista-productos');
    } catch (error) {
        console.error("Error al crear producto:", error);
    }
});

async function buscarProducto() {
    const id = document.getElementById("idBuscarProducto").value;
    try {
        const res = await fetch(API_BASE + PRODUCTOS_ENDPOINTS.read_one.replace("{id}", id));
        if (res.ok) {
            const data = await res.json();
            document.getElementById("nombreAccion").value = data.nombre;
            document.getElementById("descripcionAccion").value = data.descripcion;
            document.getElementById("precioAccion").value = data.precio;
            document.getElementById("categoriaAccion").value = data.categoria;
            alert("Producto cargado para edición.");
        } else {
            alert("Producto no encontrado.");
        }
    } catch (error) {
        console.error("Error al buscar producto:", error);
    }
}

async function actualizarProducto() {
    const id = document.getElementById("idBuscarProducto").value;
    const body = {
        nombre: document.getElementById("nombreAccion").value,
        descripcion: document.getElementById("descripcionAccion").value,
        precio: parseFloat(document.getElementById("precioAccion").value),
        categoria: document.getElementById("categoriaAccion").value
    };
    try {
        const res = await fetch(API_BASE + PRODUCTOS_ENDPOINTS.update.replace("{id}", id), {
            method: "PUT",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        const result = await res.json();
        alert(result.mensaje || "Actualizado");
        listarProductos();
        mostrarSubSeccion('productos', 'lista-productos');
    } catch (error) {
        console.error("Error al actualizar producto:", error);
    }
}

async function eliminarProducto() {
    const id = document.getElementById("idBuscarProducto").value;
    try {
        const res = await fetch(API_BASE + PRODUCTOS_ENDPOINTS.delete.replace("{id}", id), { method: "DELETE" });
        const result = await res.json();
        alert(result.mensaje || "Eliminado");
        listarProductos();
        mostrarSubSeccion('productos', 'lista-productos');
    } catch (error) {
        console.error("Error al eliminar producto:", error);
    }
}

// Inicialización del módulo
mostrarSubSeccion('productos', 'crear-producto');
listarProductos();
