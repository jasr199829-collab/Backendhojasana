from configs.supabase_config import supabase
from app.domain.request.AddAnalisisRequestDto import AddAnalisisRequestDto

def AddAnalysis(request:AddAnalisisRequestDto):
    try:
        response = supabase.table('Analisis').insert({
            "idUsuario":request.idUsuario,
            "tipo":request.tipo,
            "tiempo_procesamiento":request.tiempo_procesamiento,
            "confianza":request.confianza,
            "url_imagen":request.url_imagen,
        }).execute()

        return response.data
    except Exception as e:
        raise Exception(f"Error al crear a un usuario: {e}")
    
def ListAnalysis(idUsuario:str):
    try:
        response = (
            supabase.table('Analisis')
            .select('idAnalisis,tipo,tiempo_procesamiento,confianza,url_imagen')
            .eq('idUsuario',idUsuario)
            .limit(3)
            .order("fecha", desc=True)
            .execute()
        )
        return response.data if response.data else []
    except Exception as e:
        raise Exception(f"Error al listar los analisis: {e}")
    
def AverageAnalysis(idUsuario:str):
    try:
        response = (
            supabase.table('Analisis')
            .select('tiempo_procesamiento,confianza')
            .eq('idUsuario',idUsuario)
            .execute()
        )
        rows = response.data if response.data else []

        if not rows:
            return {}

        # Convertir a float porque vienen como text
        tiempos = [float(r["tiempo_procesamiento"]) for r in rows if r["tiempo_procesamiento"]]
        confianzas = [float(r["confianza"]) for r in rows if r["confianza"]]

        promedio_tiempo = round(sum(tiempos) / len(tiempos), 3) if tiempos else 0
        promedio_confianza = round(sum(confianzas) / len(confianzas), 2) if confianzas else 0

        return {
            "promedio_tiempo": promedio_tiempo,
            "promedio_confianza": promedio_confianza
        }
    except Exception as e:
        raise Exception(f"Error al obtener los promedios de los analisis: {e}")


def PrecisionPorTipo(idUsuario: str):
    try:
        response = (
            supabase.table("Analisis")
            .select("tipo, confianza")
            .eq("idUsuario", idUsuario)
            .execute()
        )
        rows = response.data if response.data else []

        if not rows:
            return {}

        grupos = {}
        for r in rows:
            tipo = r["tipo"]
            confianza = float(r["confianza"]) if r["confianza"] else 0
            if tipo not in grupos:
                grupos[tipo] = []
            grupos[tipo].append(confianza)

        # Calcular promedio por tipo
        promedios = [
            {"tipo": tipo, "precision": round(sum(vals) / len(vals), 2)}
            for tipo, vals in grupos.items()
        ]

        return promedios

    except Exception as e:
        raise Exception(f"Error al calcular precisión por tipo: {e}")