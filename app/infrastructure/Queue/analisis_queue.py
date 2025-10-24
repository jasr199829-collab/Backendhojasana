import numpy as np
import cv2
import tensorflow as tf
import uuid
import time
from PIL import Image
from io import BytesIO
import base64
import os
import threading

from app.infrastructure.repository.analisis_repository import AddAnalysis
from app.domain.request.ImagenRequestDto import ImagenRequestDto
from app.domain.request.AddAnalisisRequestDto import AddAnalisisRequestDto
from app.infrastructure.storage.supabase_storage import Upload

# === CONFIGURACIÓN VISUAL ===
FONT_SIZE = 0.8
FONT_THICKNESS = 2
RECT_COLOR = (0, 255, 0)

# === Cargar modelo y clasificadores solo una vez ===
model_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'models', 'modelo_plantas.tflite'))
interpreter = tf.lite.Interpreter(model_path=model_path)
interpreter.allocate_tensors()
input_index = interpreter.get_input_details()[0]['index']
output_index = interpreter.get_output_details()[0]['index']
etiquetas = ["Healthy", "Powdery", "Rust"]
# face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def Resultados_Analisis(idUsuario, frame, tipo,tiempo,confianza):
    nombre_imagen = f"{uuid.uuid4()}.jpg"
    url = Upload(frame=frame, nombre_archivo=nombre_imagen)
    confianza_str = f"{confianza:.2f}"
    data = AddAnalisisRequestDto(idUsuario=idUsuario,tipo=tipo,tiempo_procesamiento=str(tiempo),confianza=confianza_str,url_imagen=url)
    return AddAnalysis(request=data)


def Anality_Imagen(idUsuario: str,imagen:ImagenRequestDto):
    start_time = time.time()
    image_data = imagen.base64.split(',')[1]
    image_bytes = base64.b64decode(image_data)
    image = Image.open(BytesIO(image_bytes)).convert("RGB")
    frame = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    # frame = cv2.flip(frame, 1)


    # gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)


    # === Preprocesar imagen completa (no caras) ===
    input_shape = interpreter.get_input_details()[0]['shape']  # ej: [1, 224, 224, 3]
    target_size = (input_shape[1], input_shape[2])

    resized = cv2.resize(frame, target_size) / 255.0
    input_data = np.expand_dims(resized, axis=0).astype(np.float32)

    # === Ejecutar modelo ===
    interpreter.set_tensor(input_index, input_data)
    interpreter.invoke()
    prediction = interpreter.get_tensor(output_index)

    predicted_class = np.argmax(prediction)
    confidence = np.max(prediction) * 100
    texto = etiquetas[predicted_class]

    # Dibujar resultado en la imagen
    cv2.putText(frame, f"{texto} ({confidence:.2f}%)", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, FONT_SIZE, RECT_COLOR, FONT_THICKNESS)

    tiempo_procesamiento = round(time.time() - start_time, 2)

    tiempo_procesamiento = round(time.time() - start_time, 2)
    # Guardar el resultado en segundo plano
    # threading.Thread(target=Resultados_Analisis, args=(idUsuario, frame.copy(), texto,tiempo_procesamiento, confidence)).start()
    resultado = Resultados_Analisis(idUsuario=idUsuario,frame=frame.copy(),tipo=texto,tiempo=tiempo_procesamiento,confianza=confidence)
    
    return resultado
