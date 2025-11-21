from database import engine, Base
import models # importa para registrar los modelos en Base

if __name__ == '__main__':
    print("Creando tablas...")
    Base.metadata.create_all(engine)
    print("Tablas creadas en restaurante.db")