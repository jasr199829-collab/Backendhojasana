from pydantic import BaseModel

class ImagenRequestDto(BaseModel):
    base64:str