# Здесь настраиваем подключение к БАЗЕ ДАННЫХ



from sqlalchemy import create_engine, registry
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import Table, Column, Integer, String, Float



# (1) ---------------------------------------------------------------------
# Строка подключения для SQLite
"""
Файл будет создан автоматически при первом подключении.
Обратите внимание на формат URL для SQLite, 
обычно используется три слэша (sqlite:///) для относительного пути к файлу ecommerce.db. 
Для абсолютного пути используйте четыре слэша, 
например, sqlite:////absolute/path/to/ecommerce.db.
"""

# Также SQLAlchemy поддерживает различные базы данных через единый формат URL:
# dialect+driver://username:password@host:port/database

# Пример для PostgreSQL:
# DATABASE_URL = "postgresql+psycopg2://username:password@localhost:5432/dbname"

DATABASE_URL = "sqlite:///ecommerce.db"  # эквивалент sqlite+sqlite3:///ecommerce.db.


# Создаём Engine  (ПОКА СИНХРОННОЕ ПОДКЛЮЧЕНИЕ К БД)
"""cам по себе engine ничего не выполняет — он ждёт, 
пока у него попросят соединение. 
echo=True включает логирование всех SQL-запросов в консоль (удобно для отладки).
"""
engine = create_engine(DATABASE_URL, echo=True)







# (2) ---------------------------------------------------------------------
# добавим фабрику сеансов (sessionmaker) и базовый класс (DeclarativeBase) 

# то фабрика, а не сам сеанс. Она создаёт новые экземпляры 
# сеансов (Session) при вызове, например, 
# session = SessionLocal()

# В FastAPI мы будем создавать НОВЫЙ СЕАНС ДЛЯ КАЖДОГО HTTP-запроса, 
# чтобы изолировать транзакции

"""
это фабрика сессий, а не сессия. Каждый вызов SessionLocal() 
создаёт новую сессию, привязанную к engine
"""
SessionLocal = sessionmaker(bind=engine)



# Определяем базовый класс для моделей

# Все модели (например, Category и Product) будут наследоваться от Base, 
# чтобы SQLAlchemy могла сопоставить их с таблицами и управлять связями, 
# такими как "один-ко-многим" между категориями и товарами.

"""
базовый класс для всех моделей. Он хранит метаданные (описание таблиц) 
и умеет создавать таблицы в БД
"""

class Base(DeclarativeBase):
    """Базовый класс, пустой --- на его основе будут созданы модели-объекты-таблицы с полями в БД"""
    # Base.metadata — это MetaData, Base.registry — это registry

    pass


"""ИТОГО
Engine🚗 Курьерская службаУправляет транспортом (соединениями) до ресторана (БД)
Base/DeclarativeBase📋 Меню ресторанаОписывает что есть в ресторане (таблицы, блюда)
Session👨‍🍳 ОфициантОбслуживает конкретный заказ (транзакцию)
"""




















# (3) ---------------------------------------------------------------------
# определим таблицы и их поля в БД

# современный подход - ДЕКЛАРАТИВНОЕ отображение
# ОБЪЕКТ = ТАБЛИЦА БД

class Product(Base):    
    __tablename__ = "products"  # имя таблицы в БД

    # определяем столбцы таблицы
    id = Column(Integer,  # тип данных
                 primary_key=True, # первичный ключ для скоростного поиска
                 index=True
                 )
    name = Column(String, 
                  nullable=False  # не может быть пустой
                  )
    description = Column(String)
    price = Column(Float, 
                   nullable=False
                   )


# альтернативный вариант - ИМПЕРАТИВНОЕ отображение, более гибкий
# ОБЪЕКТ != ТАБЛИЦА БД  (можно их создать раздельно, но связать).

# используется, если сложные таблицы, или если уже есть база данных и 
# нужно с ней как-то работать.
# есть утилиты типа sqlacodegen, которые подключаются к БД и генерируют 
# черновики моделей. А дальше мы выбрасываем лишнее, оставляя только то, 
# с чем реально будем работать

"""
Вместо определения классов вы вручную создаете объекты Table 
и связываете их с метаданными базы данных. Этот подход более низкоуровневый 
и предоставляет полный контроль над структурой базы данных
"""
# создаём реестр и передаём общие метаданные
mapper_registry = registry()  # реестр
metadata = mapper_registry.metadata  # контейнер для описаний таблиц, 

# Определяем ТАБЛИЦУ
products_table = Table(
    "products2",
    metadata, # и когда вы создаёте Table(..., metadata, ...), эта таблица регистрируется внутри metadata
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False),
    Column("description", String),
    Column("price", Float, nullable=False)
)

# Создаем таблицы в базе данных
metadata.create_all(engine)


# подвязываем python объект к этой таблице, т.е. создаем ORM модель
class Product2:
    def __init__(self, name, description, price):
        self.name = name
        self.description = description
        self.price = price

mapper_registry.map_imperatively(Product2, products_table)



# или работаем без ORM (нет никаких сессий), только голый CORE

from sqlalchemy import insert, select

with engine.begin() as conn: # транзакция
    conn.execute(insert(products_table).values(  # выполнение
        name="Laptop", description="...", price=999.0
    ))
    rows = conn.execute(select(products_table)).all()



