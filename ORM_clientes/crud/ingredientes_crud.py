from database import get_session
from models import Ingrediente

def crear_ingrediente(nombre: str, costo: float = 0.0):
    with get_session() as session:
        ing = Ingrediente(nombre=nombre, costo=costo)
        session.add(ing)
        session.commit()
        session.refresh(ing)
        return ing

def listar_ingredientes(limit: int = 100):
    with get_session() as session:
        return session.query(Ingrediente).limit(limit).all()


def obtener_ingrediente(id:int):
    with get_session() as session:
        return session.get(Ingrediente, id)


def actualizar_ingrediente(id:int, **kwargs):
    with get_session() as session:
        ing = session.get(Ingrediente, id)
        if not ing:
            return None
        for k,v in kwargs.items():
            setattr(ing, k, v)
        session.add(ing)
        session.commit()
        session.refresh(ing)
        return ing


def eliminar_ingrediente(id:int):
    with get_session() as session:
        ing = session.get(Ingrediente, id)
        if not ing:
            return False
        session.delete(ing)
        session.commit()
        return True