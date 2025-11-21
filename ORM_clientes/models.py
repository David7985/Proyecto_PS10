from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

# Many-to-many between Menu and Ingrediente (si quieres asociar ingredientes a platos)
menu_ingrediente = Table(
    'menu_ingrediente',
    Base.metadata,
    Column('menu_id', Integer, ForeignKey('menus.id')),
    Column('ingrediente_id', Integer, ForeignKey('ingredientes.id')))


class Cliente(Base):
    __tablename__ = 'clientes'
    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    correo = Column(String, nullable=True)
    telefono = Column(String, nullable=True)

    pedidos = relationship('Pedido', back_populates='cliente')


    def __repr__(self):
        return f"<Cliente(id={self.id}, nombre={self.nombre})>"


class Ingrediente(Base):
    __tablename__ = 'ingredientes'
    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    costo = Column(Float, default=0.0)

    def __repr__(self):
        return f"<Ingrediente(id={self.id}, nombre={self.nombre})>"


class Menu(Base):
    __tablename__ = 'menus'
    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    precio = Column(Float, nullable=False)
    descripcion = Column(String, nullable=True)

    ingredientes = relationship('Ingrediente', secondary=menu_ingrediente)
    pedidos_items = relationship('PedidoItem', back_populates='menu')


    def __repr__(self):
        return f"<Menu(id={self.id}, nombre={self.nombre}, precio={self.precio})>"

class Pedido(Base):
    __tablename__ = 'pedidos'
    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey('clientes.id'))
    fecha = Column(DateTime, default=datetime.utcnow)
    total = Column(Float, default=0.0)

    cliente = relationship('Cliente', back_populates='pedidos')
    items = relationship('PedidoItem', back_populates='pedido', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Pedido(id={self.id}, cliente_id={self.cliente_id}, total={self.total})>"

class PedidoItem(Base):
    __tablename__ = 'pedido_items'
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey('pedidos.id'))
    menu_id = Column(Integer, ForeignKey('menus.id'))
    cantidad = Column(Integer, default=1)
    precio_unit = Column(Float, default=0.0)

    pedido = relationship('Pedido', back_populates='items')
    menu = relationship('Menu', back_populates='pedidos_items')

    def __repr__(self):
        return f"<PedidoItem(id={self.id}, menu_id={self.menu_id}, cantidad={self.cantidad})>"