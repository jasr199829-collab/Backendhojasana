from pydantic import BaseModel

class LoginRepuestDto(BaseModel):
    email:str
    password:str