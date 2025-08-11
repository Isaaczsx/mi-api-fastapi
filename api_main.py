# api_main.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import trabajo_db as trabajo
import trabajo  # para cálculo y cita externa

app = FastAPI(title="API de Mecánica y Registros")

@app.get("/registros")
def api_listar_todos():
    return trabajo.listar_todos()

@app.get("/registros/{ident}")
def api_buscar_por_id(ident: str):
    registro = trabajo.buscar_por_id(ident)
    if not registro:
        raise HTTPException(status_code=404, detail="No encontrado")
    return registro

@app.post("/registros")
def api_agregar_registro(registro: dict):
    ok = trabajo.agregar_registro(registro)
    if not ok:
        raise HTTPException(status_code=400, detail="El ID ya existe")
    return {"mensaje": "Registro agregado"}

@app.delete("/registros/{ident}")
def api_eliminar_por_id(ident: str):
    ok = trabajo.eliminar_por_id(ident)
    if not ok:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"mensaje": "Registro eliminado"}

@app.put("/registros/{ident}")
def api_actualizar_registro(ident: str, nuevos_datos: dict):
    ok = trabajo.actualizar_registro(ident, nuevos_datos)
    if not ok:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"mensaje": "Registro actualizado"}

@app.get("/calculos/potencia")
def api_calcular_potencia(trabajo_val: float, tiempo: float):
    try:
        potencia = trabajo.calcular_potencia_valor(trabajo_val, tiempo)
        return {"potencia": potencia}
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="Tiempo no puede ser cero")

@app.get("/calculos/fuerza")
def api_calcular_fuerza(masa: float, aceleracion: float):
    fuerza = trabajo.calcular_fuerza_valor(masa, aceleracion)
    return {"fuerza": fuerza}

@app.get("/calculos/masa")
def api_calcular_masa(fuerza: float, aceleracion: float):
    try:
        masa = trabajo.calcular_masa_valor(fuerza, aceleracion)
        return {"masa": masa}
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="Aceleración no puede ser cero")

@app.get("/cita")
def api_cita_cientifica():
    return trabajo.obtener_cita_cientifica()
