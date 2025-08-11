# trabajo.py
from typing import List, Dict
import requests
import json
import os

DATA_FILE = "data.json"
ARCHIVO_DATOS = "datos_mecanica.txt"

def cargar_datos() -> List[Dict]:
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_datos(datos: List[Dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

def listar_todos() -> List[Dict]:
    return cargar_datos()

def buscar_por_id(ident: str) -> Dict:
    datos = cargar_datos()
    for d in datos:
        if d.get("id") == ident:
            return d
    return None

def agregar_registro(registro: Dict) -> bool:
    if buscar_por_id(registro.get("id")):
        return False
    datos = cargar_datos()
    datos.append(registro)
    guardar_datos(datos)
    return True

def eliminar_por_id(ident: str) -> bool:
    datos = cargar_datos()
    nuevo = [d for d in datos if d.get("id") != ident]
    if len(nuevo) == len(datos):
        return False
    guardar_datos(nuevo)
    return True

def actualizar_registro(ident: str, nuevos_datos: Dict) -> bool:
    datos = cargar_datos()
    for i, d in enumerate(datos):
        if d.get("id") == ident:
            datos[i].update(nuevos_datos)
            guardar_datos(datos)
            return True
    return False

def calcular_potencia_valor(trabajo: float, tiempo: float) -> float:
    return trabajo / tiempo

def calcular_fuerza_valor(masa: float, aceleracion: float) -> float:
    return masa * aceleracion

def calcular_masa_valor(fuerza: float, aceleracion: float) -> float:
    return fuerza / aceleracion

def obtener_cita_cientifica():
    try:
        response = requests.get("https://api.quotable.io/random?tags=science")
        response.raise_for_status()
        cita = response.json()
        return {"content": cita["content"], "author": cita["author"]}
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
    except json.JSONDecodeError:
        return {"error": "No se pudo decodificar la respuesta JSON"}
