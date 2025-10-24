from app.domain.request.ImagenRequestDto import ImagenRequestDto
from app.infrastructure.repository import analisis_repository as repository
from app.infrastructure.Queue.analisis_queue import Anality_Imagen

def AddAnalysis(idUsuario:str,request:ImagenRequestDto):
    response = Anality_Imagen(idUsuario=idUsuario,imagen=request)
    data = response[0]
    return {
        "idAnalisis": data['idAnalisis'],
        "tipo": data['tipo'],
        "tiempo_procesamiento": data['tiempo_procesamiento'],
        "confianza": data['confianza'],
        "url_imagen": data['url_imagen']
    }


def ListAnalysis(idUsuario:str):
    return  repository.ListAnalysis(idUsuario=idUsuario)


def PrecicionTipo(idUsuario:str):
    return repository.PrecisionPorTipo(idUsuario=idUsuario)

def AverageAnalysis(idUsuario:str):
    return repository.AverageAnalysis(idUsuario=idUsuario)
