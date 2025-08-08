from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from modulos.comentarios.logica.comentario_service import router as comentarios_router
from modulos.productos.logica.producto_service import router as productos_router
from modulos.administracion.logica.administracion_service import router as administracion_router
from modulos.usuarios.logica.usuario_service import router as usuarios_router
from modulos.reventa.logica.reventa_service import router as reventa_router

app = FastAPI(title="API Gateway")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(comentarios_router, prefix="/comentarios")
app.include_router(productos_router, prefix="/productos")
app.include_router(administracion_router, prefix="/admin")
app.include_router(usuarios_router, prefix="/usuarios")
app.include_router(reventa_router, prefix="/reventa")