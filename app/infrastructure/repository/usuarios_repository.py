from configs.supabase_config import supabase
from app.domain.request.AddUsuarioRequestDto import AddUsuarioRequestDto
from app.domain.request.LoginRequestDto import LoginRepuestDto
from app.domain.request.UpdUsuarioRequestDto import UpdUsuarioRequestDto

def AddUsuario(request:AddUsuarioRequestDto):
    try:
        response = supabase.table('Usuarios').insert({
            "nombre":request.nombre,
            "apellido":request.apellido,
            "email":request.email,
            "password":request.password
        }).execute()

        return response.data
    except Exception as e:
        print(f"Error al crear a un usuario: {e}")
        return None
    
def FindUsuario(idUsuario:str):
    try:
        response = supabase.table('Usuarios').select('idUsuario,nombre,apellido,email').eq('idUsuario',idUsuario).execute()
        return response.data
    except Exception as e:
        print(f"Error al buscar al usuario: {e}")
        return None
    
def EditUsuario(idUsuario:str,request:UpdUsuarioRequestDto):
    try:
        response = supabase.table('Usuarios').update({
            "nombre":request.nombre,
            "apellido":request.apellido,
            "email":request.email
        }).eq('idUsuario',idUsuario).execute()

        return response.data
    except Exception as e:
        print(f"Error al crear a un usuario: {e}")
        return None


def AuhtenticacionUser(request:LoginRepuestDto):
    try:
        response = supabase.table('Usuarios').select('idUsuario,nombre,apellido,email,password').eq('email',request.email).eq('password',request.password).execute()
        return response.data
    except Exception as e:
        print(f"Error al autenticarse: {e}")
        return None