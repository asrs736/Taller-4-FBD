from datetime import datetime
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pymongo import MongoClient

app = FastAPI()

# Configuración de CORS para permitir peticiones desde cualquier cliente
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# ==========================================
# Configuración de Base de Datos
# ==========================================

# NOTA: Para despliegue, utilice la variable de entorno MONGO_URI:
client = MongoClient(os.environ["MONGO_URI"])
db= client["ISIS2304J07202610"]



# ==========================================
# Endpoints
# ==========================================

@app.get("/")
def inicio():
    """Endpoint de verificación de estado."""
    return {"estado": "API funcionando correctamente"}


# Prueba, ignorar
@app.get("/comentarios")
def get_comentarios():
    """Endpoint de verificación de estado."""
    comentarios = list(db["comentarios_bares"].find({},{"_id":0}))
    return comentarios
# Prueba, ignorar
@app.get("/eventos")
def get_eventos():
    """Endpoint de verificación de estado."""
    eventos = list(db["eventos"].find({},{"_id":0}))
    return eventos



@app.get('/bares/{bar_id}/comentarios')
def get_comentarios(bar_id: int):
    """Retorna la lista de comentarios asociados a un bar."""
    # Obtener lista con comentarios de un bar
    comentarios = list(db["comentarios_bares"].find({"bar_id":bar_id},{"_id":0}))
    return comentarios

@app.post('/bares/{bar_id}/comentarios')
def post_comentario(bar_id: int, datos: dict):
    """Crea un nuevo comentario para un bar específico."""
    datos['bar_id'] = bar_id
    datos['fecha'] = datetime.now().isoformat()
    # Insertar el comentario en la base de datos
    db["comentarios_bares"].insert_one(datos)
    return {'mensaje': 'Comentario guardado'}

# Implementar GET /bares/{bar_id}/eventos
# Retornar todos los eventos de un bar desde la colección 'eventos'
@app.get('/bares/{bar_id}/eventos')
def get_eventos_bar(bar_id: int):
    eventos = list(db["eventos"].find({"bar_id":bar_id},{"_id":0}))
    return eventos


# Implementar POST /bares/{bar_id}/eventos  
# Insertar un evento en la colección 'eventos'
# Nota: Agregar 'bar_id' y 'fecha_creacion' al documento antes de guardarlo
@app.post("/bares/{bar_id}/eventos")
def post_evento_bar(bar_id: int, datos:dict):
    datos['bar_id'] = bar_id
    datos['fecha_creacion'] = datetime.now().isoformat()
    db["eventos"].insert_one(datos)
    return {"mensaje": "Evento guardado"}
