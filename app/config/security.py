from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status,Request
from app.infrastructure.authentication.jwt_authentication import verificar_token

security = HTTPBearer()

async def validar_token(request: Request):
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    if not token:
        return {
            "error": 'Token no proporcionado' 
        }
    try:
        payload = verificar_token(token=token)
        return {
            "uid":payload.get("idUsuario"),
            "email":payload.get("email")
        }
    except HTTPException as e:
        return {"error":e}
    except Exception as e:
        return {"error":str(e)}
    