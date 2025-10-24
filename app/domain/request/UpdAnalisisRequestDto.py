from pydantic import BaseModel

class UpdAnalisisRequestDto(BaseModel):
    idAnalisis:str
    url_imagen:str