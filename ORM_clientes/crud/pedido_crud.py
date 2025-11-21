from database import get_session
from models import Pedido, PedidoItem, Menu


def crear_pedido(cliente_id:int, items: list):
    """
    items: lista de dicts [{'menu_id': 1, 'cantidad': 2}, ...]
    """
    with get_session() as session:
        pedido = Pedido(cliente_id=cliente_id)
        session.add(pedido)
        session.flush() # para obtener id de pedido si se necesita

        total = 0.0
        for it in items:
            menu = session.get(Menu, it['menu_id'])
            if not menu:
                continue
            cantidad = int(it.get('cantidad', 1))
            precio_unit = menu.precio
            item = PedidoItem(pedido_id=pedido.id, menu_id=menu.id, cantidad=cantidad, precio_unit=precio_unit)
            session.add(item)
            total += precio_unit * cantidad

        pedido.total = total
        session.commit()
        session.refresh(pedido)
        return pedido

def obtener_pedidos(limit:int=100):
    with get_session() as session:
        return session.query(Pedido).limit(limit).all()

def obtener_pedido(id:int):
    with get_session() as session:
        return session.get(Pedido, id)

def eliminar_pedido(id:int):
    with get_session() as session:
        p = session.get(Pedido, id)
        if not p:
            return False
        session.delete(p)
        session.commit()
        return True