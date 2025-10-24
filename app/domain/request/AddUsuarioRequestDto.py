from pydantic import BaseModel

class AddUsuarioRequestDto(BaseModel):
    nombre:str
    apellido:str
    email:str
    password:str