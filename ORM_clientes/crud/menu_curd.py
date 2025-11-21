from database import get_session
from models import Menu, Ingrediente

def crear_menu(nombre:str, precio:float, descripcion:str=None, ingrediente_ids: list = None):
    with get_session() as session:
        menu = Menu(nombre=nombre, precio=precio, descripcion=descripcion)
        if ingrediente_ids:
            ingredientes = session.query(Ingrediente).filter(Ingrediente.id.in_(ingrediente_ids)).all()
            menu.ingredientes = ingredientes
        session.add(menu)
        session.commit()
        session.refresh(menu)
        return menu

def listar_menus(limit:int=100):
    with get_session() as session:
        return session.query(Menu).limit(limit).all()

def obtener_menu(id:int):
    with get_session() as session:
        return session.get(Menu, id)

def actualizar_menu(id:int, **kwargs):
    with get_session() as session:
        menu = session.get(Menu, id)
        if not menu:
            return None
        ingrediente_ids = kwargs.pop('ingrediente_ids', None)
        for k,v in kwargs.items():
            setattr(menu, k, v)
        if ingrediente_ids is not None:
            ingredientes = session.query(Ingrediente).filter(Ingrediente.id.in_(ingrediente_ids)).all()
            menu.ingredientes = ingredientes
        session.add(menu)
        session.commit()
        session.refresh(menu)
        return menu

def eliminar_menu(id:int):
    with get_session() as session:
        menu = session.get(Menu, id)
        if not menu:
            return False
        session.delete(menu)
        session.commit()
        return True