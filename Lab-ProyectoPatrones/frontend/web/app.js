// =============================================================================
// VARIABLES GLOBALES Y CONFIGURACIÓN
// =============================================================================

let usuarioActual = null;

// Referencias a los contenedores principales
const loginContainer = document.getElementById('login-container');
const appContainer = document.getElementById('app-container');

// Mapa de referencias a los enlaces de navegación
const navLinks = {
    comentarios: document.getElementById('nav-comentarios'),
    productos: document.getElementById('nav-productos'),
    usuarios: document.getElementById('nav-usuarios'),
    administracion: document.getElementById('nav-administracion'),
    reventa: document.getElementById('nav-reventa')
};

// Definición de permisos por rol
const permisosPorRol = {
    ADMIN: ['comentarios', 'productos', 'usuarios', 'administracion', 'reventa'],
    REVENDEDOR: ['comentarios', 'productos', 'usuarios', 'reventa'],
    VENDEDOR: ['comentarios', 'productos', 'usuarios'],
    COMPRADOR: ['comentarios', 'productos', 'usuarios'],
    DONADOR: ['comentarios', 'productos', 'usuarios']
};

// =============================================================================
// NAVEGACIÓN Y CARGA DINÁMICA DE MÓDULOS
// =============================================================================

async function cargarModulo(modulo) {
    if (!usuarioActual || !permisosPorRol[usuarioActual.rol.toUpperCase()].includes(modulo)) {
        console.warn(`Acceso denegado al módulo '${modulo}'.`);
        return;
    }
    
    const container = document.getElementById(modulo);
    if (!container) return;

    document.querySelectorAll(".seccion").forEach(s => s.style.display = "none");
    container.style.display = "block";

    if (container.innerHTML.trim() !== "") return;

    try {
        const resHtml = await fetch(`templates/${modulo}.html`);
        if (!resHtml.ok) throw new Error(`HTML no encontrado.`);
        container.innerHTML = await resHtml.text();

        const resJs = await fetch(`js/modulos/${modulo}.js`);
        if (resJs.ok) {
            const script = document.createElement('script');
            script.textContent = await resJs.text();
            document.body.appendChild(script).remove();
        }
    } catch (error) {
        console.error(`Error al cargar el módulo '${modulo}':`, error);
        container.innerHTML = `<p class="error">Error al cargar el módulo.</p>`;
    }
}

function mostrarSeccion(id) {
    cargarModulo(id);
}

// =============================================================================
// FUNCIONES DE AUTENTICACIÓN Y VISIBILIDAD
// =============================================================================

function actualizarVisibilidadGeneral() {
    if (usuarioActual) {
        loginContainer.style.display = 'none';
        appContainer.style.display = 'block';
        actualizarVisibilidadModulos();
    } else {
        loginContainer.style.display = 'flex';
        appContainer.style.display = 'none';
    }
}

function actualizarVisibilidadModulos() {
    const rol = usuarioActual ? usuarioActual.rol.toUpperCase() : null;
    
    Object.values(navLinks).forEach(link => link.style.display = 'none');
    document.querySelectorAll(".seccion").forEach(s => s.style.display = "none");

    if (rol && permisosPorRol[rol]) {
        const modulosPermitidos = permisosPorRol[rol];
        modulosPermitidos.forEach(modulo => {
            if (navLinks[modulo]) {
                navLinks[modulo].style.display = 'inline';
            }
        });

        if (modulosPermitidos.length > 0) {
            mostrarSeccion(modulosPermitidos[0]);
        }
    }
}

async function loginUsuario() {
    const email = document.getElementById("loginEmail").value;
    const password = document.getElementById("loginPassword").value;
    
    if (!email || !password) {
        alert("Por favor ingrese email y contraseña.");
        return;
    }
    
    try {
        const res = await fetch(API_BASE + USUARIOS_ENDPOINTS.login, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({email, password})
        });
        
        const data = await res.json();
        
        if (res.ok) {
            usuarioActual = data.usuario;
            document.getElementById("userWelcome").textContent = `Bienvenido, ${usuarioActual.nombre}`;
            actualizarVisibilidadGeneral();
            alert("Inicio de sesión exitoso.");
        } else {
            alert(data.detail || "Error en el login.");
        }
    } catch (error) {
        alert("Error de conexión: " + error.message);
    }
}

function logout() {
    usuarioActual = null;
    document.getElementById("loginEmail").value = "";
    document.getElementById("loginPassword").value = "";
    actualizarVisibilidadGeneral();
    alert("Sesión cerrada.");
}

// =============================================================================
// INICIALIZACIÓN
// =============================================================================

window.addEventListener('DOMContentLoaded', function() {
    actualizarVisibilidadGeneral();
});
