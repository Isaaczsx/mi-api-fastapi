# trabajo_db.py
import os
from sqlalchemy import create_engine, Column, String, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")  # fallback local SQLite para pruebas

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Registro(Base):
    __tablename__ = "registros"
    id = Column(String, primary_key=True, index=True)
    nombre = Column(String)
    carrera = Column(String)
    asignaturas = Column(JSON)

Base.metadata.create_all(bind=engine)

def listar_todos():
    db = SessionLocal()
    registros = db.query(Registro).all()
    db.close()
    return [ {"id": r.id, "nombre": r.nombre, "carrera": r.carrera, "asignaturas": r.asignaturas} for r in registros ]

def buscar_por_id(ident):
    db = SessionLocal()
    registro = db.query(Registro).filter(Registro.id == ident).first()
    db.close()
    if registro:
        return {"id": registro.id, "nombre": registro.nombre, "carrera": registro.carrera, "asignaturas": registro.asignaturas}
    return None

def agregar_registro(registro):
    db = SessionLocal()
    exists = db.query(Registro).filter(Registro.id == registro.get("id")).first()
    if exists:
        db.close()
        return False
    nuevo = Registro(
        id=registro.get("id"),
        nombre=registro.get("nombre"),
        carrera=registro.get("carrera"),
        asignaturas=registro.get("asignaturas", [])
    )
    db.add(nuevo)
    db.commit()
    db.close()
    return True

def eliminar_por_id(ident):
    db = SessionLocal()
    registro = db.query(Registro).filter(Registro.id == ident).first()
    if not registro:
        db.close()
        return False
    db.delete(registro)
    db.commit()
    db.close()
    return True

def actualizar_registro(ident, nuevos_datos):
    db = SessionLocal()
    registro = db.query(Registro).filter(Registro.id == ident).first()
    if not registro:
        db.close()
        return False
    for k,v in nuevos_datos.items():
        setattr(registro, k, v)
    db.commit()
    db.close()
    return True
