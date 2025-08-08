const API_BASE = "http://localhost:8000";
const ENDPOINTS = {
    create: "/comentarios/",
    read_all: "/comentarios/",
    read_one: "/comentarios/{id}",
    update: "/comentarios/{id}",
    delete: "/comentarios/{id}"
};

const PRODUCTOS_ENDPOINTS = {
    create: "/productos/",
    read_all: "/productos/",
    read_one: "/productos/{id}",
    update: "/productos/{id}",
    delete: "/productos/{id}"
};

const USUARIOS_ENDPOINTS = {
    registro: "/usuarios/registro",
    login: "/usuarios/login",
    read_all: "/usuarios/",
    read_one: "/usuarios/{email}",
    update: "/usuarios/{email}",
    delete: "/usuarios/{email}",
    cambiar_password: "/usuarios/{email}/cambiar-password",
    perfil: "/usuarios/{email}/perfil",
    historial_compras: "/usuarios/{email}/historial-compras",
    historial_publicaciones: "/usuarios/{email}/historial-publicaciones"
};

const ADMIN_ENDPOINTS = {
    usuarios: "/admin/usuarios",
    usuario_by_id: "/admin/usuarios/{id}",
    publicaciones: "/admin/publicaciones",
    publicacion_by_id: "/admin/publicaciones/{id}",
    moderar_publicacion: "/admin/publicaciones/{id}/moderar",
    categorias: "/admin/categorias",
    categoria_by_id: "/admin/categorias/{id}",
    estadisticas: "/admin/estadisticas",
    estadisticas_tipo: "/admin/estadisticas/tipo/{tipo}",
    estadisticas_periodo: "/admin/estadisticas/periodo/{periodo}",
    dashboard: "/admin/dashboard"
};

const REVENTA_ENDPOINTS = {
    lotes: "/reventa/lotes",
    lote_by_id: "/reventa/lotes/{id}",
    inventario: "/reventa/inventario",
    inventario_revendedor: "/reventa/inventario/{revendedor_email}",
    inventario_by_id: "/reventa/inventario/{id}",
    pedidos: "/reventa/pedidos",
    pedidos_revendedor: "/reventa/pedidos/{revendedor_email}",
    pedido_estado: "/reventa/pedidos/{id}/estado",
    ventas: "/reventa/ventas",
    ventas_revendedor: "/reventa/ventas/{revendedor_email}",
    estadisticas: "/reventa/estadisticas/{revendedor_email}"
};
