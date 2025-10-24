from fastapi import APIRouter,Depends,HTTPException
from fastapi.responses import JSONResponse
from app.domain.request.ImagenRequestDto import ImagenRequestDto
from app.application.service.analisis_service import AddAnalysis,ListAnalysis,PrecicionTipo,AverageAnalysis
from app.config.security import validar_token
import logging


analisis_router= APIRouter()
logging = logging.getLogger("uvicorn")


@analisis_router.post('/add-analysis',summary="Comenzar en analizar imagen", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_analysis": Anlisis,
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_analysis": Lista el analisis,
}
""")
def Add_Analysis(request:ImagenRequestDto,auth=Depends(validar_token)):
    try:
        logging.info('Iniciando el analisis de la imagen !!!!')

        if "error" in auth:
            raise Exception(auth["error"])

        idUsuario = auth['uid']
        response = AddAnalysis(idUsuario=idUsuario,request=request)

        return JSONResponse(
            status_code=200,  
            content={
                "exito": True,
                "mensajeError": '',
                "_analysis":response
            }
        )
    except HTTPException as e:
        logging.error(f"Error en el analisis: {str(e)}")
        return JSONResponse(
            status_code=500,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    except Exception as e:
        logging.error(f"Error en el analisis: {str(e)}")
        return JSONResponse(
            status_code=400,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    

@analisis_router.get('/list-analysis',summary="Listar analisis", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_analysis": Anlisis[],
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_analysis": Lista el analisis,
}
""")
def List_Analysis(auth=Depends(validar_token)):
    try:
        logging.info('Iniciando el analisis de la imagen !!!!')

        if "error" in auth:
            raise Exception(auth["error"])

        idUsuario = auth['uid']
        response = ListAnalysis(idUsuario=idUsuario)

        return JSONResponse(
            status_code=200,  
            content={
                "exito": True,
                "mensajeError": '',
                "_analysis":response
            }
        )
    except HTTPException as e:
        logging.error(f"Error en el analisis: {str(e)}")
        return JSONResponse(
            status_code=500,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    except Exception as e:
        logging.error(f"Error en el analisis: {str(e)}")
        return JSONResponse(
            status_code=400,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    

@analisis_router.get('/average-analysis',summary="Promedios de los analisis", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_average": Anlisis[],
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_average": Lista el promedio de los analisis,
}
""")
def Average_Analysis(auth=Depends(validar_token)):
    try:
        logging.info('Iniciando el promedio de los analisis !!!!')

        if "error" in auth:
            raise Exception(auth["error"])

        idUsuario = auth['uid']
        response = AverageAnalysis(idUsuario=idUsuario)

        return JSONResponse(
            status_code=200,  
            content={
                "exito": True,
                "mensajeError": '',
                "_average":response
            }
        )
    except HTTPException as e:
        logging.error(f"Error en el promedio de los analisis: {str(e)}")
        return JSONResponse(
            status_code=500,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    except Exception as e:
        logging.error(f"Error en el promedio de los analisis: {str(e)}")
        return JSONResponse(
            status_code=400,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    
@analisis_router.get('/average-types-analysis',summary="Precición por los tipos de analisis", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_average_type": Anlisis[],
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_average_type": Lista la precición por tipo de los analisis,
}
""")
def Precision_Analysis(auth=Depends(validar_token)):
    try:
        logging.info('Iniciando la precición de los analisis !!!!')

        if "error" in auth:
            raise Exception(auth["error"])

        idUsuario = auth['uid']
        response = PrecicionTipo(idUsuario=idUsuario)

        return JSONResponse(
            status_code=200,  
            content={
                "exito": True,
                "mensajeError": '',
                "_average_type":response
            }
        )
    except HTTPException as e:
        logging.error(f"Error en la precición de los analisis: {str(e)}")
        return JSONResponse(
            status_code=500,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    except Exception as e:
        logging.error(f"Error en la precición de los analisis: {str(e)}")
        return JSONResponse(
            status_code=400,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    