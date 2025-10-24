from fastapi.openapi.utils import get_openapi

def custom_openapi(app):
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="HOJA SANA API",
        version="v1",
        description=(
            "HOJA SANA API es un servicio diseñado para el análisis automático de "
            "enfermedades en hojas de plantas, utilizando técnicas de visión computacional "
            "e inteligencia artificial.\n\n"
            "La API permite enviar imágenes de hojas y obtiene como resultado la clasificación "
            "de la enfermedad detectada, junto con métricas de confianza y tiempo de procesamiento. "
            "Actualmente, el sistema está entrenado para identificar y analizar las siguientes enfermedades:\n"
            "- **Powdery (Mildiu polvoriento / Moho polvoriento)**\n"
            "- **Rust (Roya)**\n\n"
            "### Funcionalidades principales\n"
            "- Carga de imágenes de hojas para análisis.\n"
            "- Procesamiento automático mediante modelos de aprendizaje profundo optimizados en `.tflite`.\n"
            "- Clasificación de enfermedades con su respectivo porcentaje de confianza.\n"
            "- Registro de resultados con metadatos (tiempo de procesamiento, URL de la imagen, usuario que realizó el análisis).\n"
            "- Cálculo de promedios de precisión y tiempos de procesamiento por usuario o por tipo de enfermedad."
        ),
        routes=app.routes,
        #  "### Casos de uso\n"
        #     "- Monitoreo agrícola: detección temprana de enfermedades foliares en cultivos.\n"
        #     "- Apoyo a investigadores: análisis masivo de muestras de hojas para validación de modelos.\n"
        #     "- Aplicaciones móviles/web: integración con apps de campo que permitan al agricultor obtener diagnósticos inmediatos."
    )
    openapi_schema["components"]["securitySchemes"] = {
        "Bearer": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
    }
    for path in openapi_schema["paths"].values():
        for method in path.values():
            method.setdefault("security", []).append({"Bearer": []})
    app.openapi_schema = openapi_schema
    return app.openapi_schema