from fastapi import FastAPI
# from apscheduler.schedulers.background import BackgroundScheduler
# RUTAS
from .api.router.usuarios_router import usuarios_route
from .api.router.analisis_router import analisis_router
# CONFIGURACIONES
from fastapi.middleware.cors import CORSMiddleware
from .config.bearer import custom_openapi
# from .sheduler_task import Limpiar_Imagenes

def create_app():
    app = FastAPI(title="Plant Leaf Disease Detector API", version="1.0.0")

    # scheduler = BackgroundScheduler()

    # @app.on_event("startup")
    # def start_scheduler():
    #     scheduler.add_job(
    #         Limpiar_Imagenes,
    #         trigger='interval',
    #         minutes=1,
    #         id='limpiar_archivos',
    #         replace_existing=True
    #     )
    #     scheduler.start()

    # REGISTRO DE LAS RUTAS
    app.include_router(analisis_router,prefix='/analysis',tags=["Analysis"])
    app.include_router(usuarios_route,prefix='/user',tags=["Users"])
    

    # INTEGRACION DEL BEARER - SWAGGER
    app.openapi = lambda:custom_openapi(app)

    # Orígenes permitidos
    origins = [
        "*"  # permitir todo (no recomendado en producción)
    ]

    # Agrega el middleware de CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,  # también puedes usar ["*"]
        allow_credentials=False,
        allow_methods=["*"],  # permite todos los métodos (GET, POST, PUT, etc.)
        allow_headers=["*"],  # permite todos los headers
    )

    return app