import os
import random
import time
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse  # <-- Añadimos esto
from google import genai

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

def leer_sensores_agricolas():
    return {
        "humedad_suelo": round(random.uniform(30.0, 65.0), 1),
        "temperatura": round(random.uniform(18.0, 38.0), 1),
        "bateria_sensor": random.randint(85, 100)
    }

def analizar_datos_con_ia(datos):
    if not client:
        return "⚠️ IA Desconectada. Falta configurar API Key."
        
    prompt = f"""
    Eres el sistema analítico de TwinSense. Datos actuales del cultivo: 
    Humedad del suelo: {datos['humedad_suelo']}%. Temperatura: {datos['temperatura']}°C.
    Actúa como un ingeniero agrónomo. Emite una alerta de estado o recomendación en un máximo estricto de 15 palabras.
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f"Error detallado: {str(e)}"

# 🔴 NUEVA RUTA PRINCIPAL: Muestra el diseño de Stitch
@app.get("/")
def mostrar_interfaz():
    return FileResponse("code.html")

# RUTA DE DATOS (El sistema nervioso)
@app.get("/api/dashboard")
def enviar_datos_a_stitch():
    datos = leer_sensores_agricolas()
    analisis = analizar_datos_con_ia(datos)
    return {
        "estado": "operativo",
        "timestamp": time.strftime("%H:%M:%S"),
        "sensores": datos,
        "analisis_ia": analisis
    }