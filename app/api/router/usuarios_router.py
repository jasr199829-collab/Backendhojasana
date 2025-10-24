from fastapi import APIRouter,Depends,HTTPException
from fastapi.responses import JSONResponse
from app.domain.request.AddUsuarioRequestDto import AddUsuarioRequestDto
from app.domain.request.LoginRequestDto import LoginRepuestDto
from app.domain.request.UpdUsuarioRequestDto import UpdUsuarioRequestDto
from app.application.service import usuarios_service as usuarioService
import logging
from app.config.security import validar_token


usuarios_route= APIRouter()
logging = logging.getLogger("uvicorn")


@usuarios_route.post('/add-user',summary="Agregar nuevo usuario", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_user": Usuarios,
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_user": Lista al usuario registrado,
}
""")
def AddUsuario(datos:AddUsuarioRequestDto):
    try:
        logging.info('Iniciando la creacion de un nuevo usuario !!!!')

        response = usuarioService.AddUsuario(datos)
        data = response[0]
        user = {
            'idUsuario':data['idUsuario'],
            'nombre':data['nombre'],
            'apellido':data['apellido'],
            'email':data['email']
        }
        return {
            "exito": True,
            "mensajeError": '',
            "_user":user
        }
    except HTTPException as e:
        logging.error(f"Error al crear el usuario: {str(e)}")
        return {
            "exito": False,
            "mensajeError": e.detail 
        }
    except Exception as e:
        logging.error(f"Error al crear el usuario: {str(e)}")
        return {
            "exito": False,
            "mensajeError": str(e)
        }
    

@usuarios_route.post('/authentication',summary="Iniciar Sesion", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_token": string,
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_token": Cadena JWT,
}
""")
def Authentication(datos:LoginRepuestDto):
    try:
        logging.info('Iniciando la autenticacion del usuario !!!!')

        response = usuarioService.AuhtenticationUser(datos)
        
        return JSONResponse(
            status_code=200,  
            content={
                "exito": True,
                "mensajeError": '',
                "_token":response
            }
        )
    except HTTPException as e:
        logging.error(f"Error en la autenticacion: {str(e)}")
        return JSONResponse(
            status_code=500, 
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    except Exception as e:
        logging.error(f"Error en la autenticacion: {str(e)}")
        return JSONResponse(
            status_code=400,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    

@usuarios_route.get('/find-user',summary="Buscar la información del usuario", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_user": Usuarios,
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_user": Lista al usuario,
}
""")
def find(auth=Depends(validar_token)):
    try:
        logging.info('Iniciando la busqueda del usuario !!!!')

        if "error" in auth:
            raise Exception(auth["error"])
        
        response = usuarioService.FindUsuario(auth['uid'])
        
        return JSONResponse(
            status_code=200,  
            content={
                "exito": True,
                "mensajeError": '',
                "_user": response
            }
        )
    except HTTPException as e:
        logging.error(f"Error en la busqueda: {str(e)}")
        return JSONResponse(
            status_code=500,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    except Exception as e:
        logging.error(f"Error en la busqueda: {str(e)}")
        return JSONResponse(
            status_code=400,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    

@usuarios_route.put('/upd-user',summary="Editar usuario", description="""
Simple Response:

```json
Types
{
  "exito": bool,
  "mensajeError": string,
  "_user": Usuarios,
}
                 
Description
{
  "exito": Indicador de exito,
  "mensajeError": Mensaje de Error,
  "_user": Lista al usuario,
}
""")
def UpdUsuario(datos:UpdUsuarioRequestDto,auth=Depends(validar_token)):
    try:
        logging.info('Iniciando la actualización del usuario !!!!')

        if "error" in auth:
            raise Exception(auth["error"])

        response = usuarioService.UpdateUsuario(idUsuario=auth['uid'],request=datos)
        data = response[0]
        user = {
            'idUsuario':data['idUsuario'],
            'nombre':data['nombre'],
            'apellido':data['apellido'],
            'email':data['email']
        }

        return JSONResponse(
            status_code=200,  
            content={
                "exito": True,
                "mensajeError": '',
                "_user": user
            }
        )
    except HTTPException as e:
        logging.error(f"Error en la actualización: {str(e)}")
        return JSONResponse(
            status_code=500,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )
    except Exception as e:
        logging.error(f"Error en la actualización: {str(e)}")
        return JSONResponse(
            status_code=400,  
            content={
                "exito": False,
                "mensajeError": str(e)
            }
        )