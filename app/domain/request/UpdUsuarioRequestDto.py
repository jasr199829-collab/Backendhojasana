from pydantic import BaseModel

class UpdUsuarioRequestDto(BaseModel):
    nombre:str
    apellido:str
    email:str