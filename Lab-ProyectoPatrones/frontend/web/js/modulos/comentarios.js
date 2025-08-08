// =============================================================================
// FUNCIONES DE COMENTARIOS
// =============================================================================

function mostrarSubSeccion(modulo, subseccion) {
    document.querySelectorAll(`#${modulo} .sub-seccion`).forEach(s => s.style.display = "none");
    document.getElementById(`${modulo}-${subseccion}`).style.display = "block";
}

async function listarComentarios() {
    try {
        const res = await fetch(API_BASE + ENDPOINTS.read_all);
        if (!res.ok) throw new Error('Error al cargar comentarios');
        const data = await res.json();
        const lista = document.getElementById("listaComentarios");
        lista.innerHTML = "";
        data.forEach(c => {
            const item = document.createElement("li");
            item.textContent = `ID: ${c.id} - ${c.usuario_email} - ${c.texto} (${c.calificacion})`;
            lista.appendChild(item);
        });
    } catch (error) {
        console.error("Error listando comentarios:", error);
    }
}

document.getElementById("formComentario").addEventListener("submit", async function(e) {
    e.preventDefault();
    const body = {
        texto: document.getElementById("texto").value,
        usuario_email: document.getElementById("email").value,
        calificacion: parseInt(document.getElementById("calificacion").value)
    };
    try {
        await fetch(API_BASE + ENDPOINTS.create, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        alert("Comentario creado.");
        listarComentarios();
        mostrarSubSeccion('comentarios', 'lista');
    } catch (error) {
        console.error("Error creando comentario:", error);
    }
});

async function buscarComentario() {
    const id = document.getElementById("idBuscar").value;
    try {
        const res = await fetch(API_BASE + ENDPOINTS.read_one.replace("{id}", id));
        if (res.ok) {
            const data = await res.json();
            document.getElementById("textoAccion").value = data.texto;
            document.getElementById("emailAccion").value = data.usuario_email;
            document.getElementById("calificacionAccion").value = data.calificacion;
            alert("Comentario cargado para edición.");
        } else {
            alert("Comentario no encontrado.");
        }
    } catch (error) {
        console.error("Error buscando comentario:", error);
    }
}

async function actualizarComentario() {
    const id = document.getElementById("idBuscar").value;
    const body = {
        texto: document.getElementById("textoAccion").value,
        usuario_email: document.getElementById("emailAccion").value,
        calificacion: parseInt(document.getElementById("calificacionAccion").value)
    };
    try {
        const res = await fetch(API_BASE + ENDPOINTS.update.replace("{id}", id), {
            method: "PUT",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(body)
        });
        const result = await res.json();
        alert(result.mensaje || "Actualizado");
        listarComentarios();
        mostrarSubSeccion('comentarios', 'lista');
    } catch (error) {
        console.error("Error actualizando comentario:", error);
    }
}

async function eliminarComentario() {
    const id = document.getElementById("idBuscar").value;
    try {
        const res = await fetch(API_BASE + ENDPOINTS.delete.replace("{id}", id), { method: "DELETE" });
        const result = await res.json();
        alert(result.mensaje || "Eliminado");
        listarComentarios();
        mostrarSubSeccion('comentarios', 'lista');
    } catch (error) {
        console.error("Error eliminando comentario:", error);
    }
}

// Inicialización del módulo de comentarios
mostrarSubSeccion('comentarios', 'crear');
listarComentarios();

