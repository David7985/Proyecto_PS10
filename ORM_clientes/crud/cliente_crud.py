from database import get_session
from models import Cliente

def crear_cliente(nombre: str, correo: str = None, telefono: str = None):
    with get_session() as session:
        cliente = Cliente(nombre=nombre, correo=correo, telefono=telefono)
        session.add(cliente)
        session.commit()
        session.refresh(cliente)
        return cliente

def obtener_clientes(limit: int = 100):
    with get_session() as session:
        return session.query(Cliente).limit(limit).all()

def obtener_cliente_por_id(cliente_id: int):
    with get_session() as session:
        return session.get(Cliente, cliente_id)

def actualizar_cliente(cliente_id: int, **kwargs):
    with get_session() as session:
        cliente = session.get(Cliente, cliente_id)
        if not cliente:
            return None
        for k, v in kwargs.items():
            setattr(cliente, k, v)
        session.add(cliente)
        session.commit()
        session.refresh(cliente)
        return cliente

def eliminar_cliente(cliente_id: int):
    with get_session() as session:
        cliente = session.get(Cliente, cliente_id)
        if not cliente:
            return False
        session.delete(cliente)
        session.commit()
        return True