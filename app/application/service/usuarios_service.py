from app.infrastructure.repository import usuarios_repository as repository
from app.domain.request.AddUsuarioRequestDto import AddUsuarioRequestDto
from app.domain.request.LoginRequestDto import LoginRepuestDto
from app.domain.request.UpdUsuarioRequestDto import UpdUsuarioRequestDto
from app.infrastructure.authentication.jwt_authentication import crear_token,verificar_token

def AddUsuario(request:AddUsuarioRequestDto):
    return repository.AddUsuario(request)

def FindUsuario(idUsuario:str):
    data = repository.FindUsuario(idUsuario=idUsuario)
    if(data):
        return data[0]
    else:
        raise Exception("Error al buscar la información del usuario")
    
def UpdateUsuario(idUsuario:str,request:UpdUsuarioRequestDto):
    data = repository.EditUsuario(idUsuario=idUsuario,request=request)
    return data

def AuhtenticationUser(request:LoginRepuestDto):
    response = repository.AuhtenticacionUser(request)

    if (response):
        usuario = response[0]  
        usuario_filtrado = {k: v for k, v in usuario.items() if k != "password"}
        return crear_token(data=usuario_filtrado)
    else :
       raise Exception('Usuario o contraseña incorrectos')




