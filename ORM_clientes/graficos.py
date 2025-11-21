from crud import pedido_crud
from models import PedidoItem
import matplotlib.pyplot as plt

# Función ejemplo: top platos por cantidad vendida
def top_platos(n=5):
    pedidos = pedido_crud.obtener_pedidos(limit=1000)
    contador = {}
    for p in pedidos:
        for it in p.items:
            nombre = it.menu.nombre
            contador[nombre] = contador.get(nombre, 0) + it.cantidad
    items = sorted(contador.items(), key=lambda x: x[1], reverse=True)[:n]
    if not items:
        print('No hay datos para graficar')
        return
    nombres, cantidades = zip(*items)
    plt.figure()
    plt.bar(nombres, cantidades)
    plt.title('Top platos')
    plt.xlabel('Plato')
    plt.ylabel('Cantidad vendida')
    plt.tight_layout()
    plt.show()