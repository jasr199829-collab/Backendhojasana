from pydantic import BaseModel

class AddAnalisisRequestDto(BaseModel):
    idUsuario:str
    tipo:str
    tiempo_procesamiento:str
    confianza:str
    url_imagen:str