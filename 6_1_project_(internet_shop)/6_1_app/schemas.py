# Здесь описываем схемы Pydantic для входных и выходных данных API


from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal







class CategoryCreate(BaseModel):
    """
    Модель для создания и обновления категории.
    Используется в POST и PUT запросах.
    """

    # Field(..., description="...") → поле обязательно, если его не передать будет ошибка валидации.
    # Field(None, description="...") → поле необязательно, и по умолчанию в нём будет None, если его не передать.

    name: str = Field(..., 
                      min_length=3, 
                      max_length=50,
                      description="Название категории (3-50 символов)")
    parent_id: int | None = Field(None, # поле необязательное и может быть None
                                  description="ID родительской категории, если есть")







class Category(BaseModel):
    """
    Модель для ответа с данными категории.
    Используется в GET-запросах.
    """
    id: int = Field(..., 
                    description="Уникальный идентификатор категории")
    is_active: bool = Field(..., 
                            description="Активность категории") # СОСТОЯНИЕ удалена категория или нет. Т.е. по факту в БД категория остается.
    
    # нужен только тем моделям, которые мы собираемся заполнять из ORM-объектов(SQLAlchemy)
    # берёт значение из атрибута объекта и записывает его в соответствующее поле Pydantic-модели
    model_config = ConfigDict(from_attributes=True)  # беспечивает совместимость с ORM, позволяя преобразовывать данные из базы в JSON-ответы.



    
    # вот эти 2 поля можно было бы просто унаследовать CategoryCreate ----->  Category(CategoryCreate)
    name: str = Field(..., 
                      description="Название категории")
    parent_id: int | None = Field(None, 
                                  description="ID родительской категории, если есть")
    









class ProductCreate(BaseModel):
    """
    Модель для создания и обновления товара.
    Используется в POST и PUT запросах.
    """
    name: str = Field(..., 
                      min_length=3, 
                      max_length=100,
                      description="Название товара (3-100 символов)")
    description: str | None = Field(None, 
                                    max_length=500,
                                    description="Описание товара (до 500 символов)")
    # Decimal --- чтобы поддерживать дробные значения (99,99) и должно быть больше нуля
    price: Decimal = Field(..., 
                           gt=0, 
                           description="Цена товара (больше 0)", 
                           decimal_places=2)
    image_url: str | None = Field(None, 
                                  max_length=200, 
                                  description="URL изображения товара")
    stock: int = Field(..., 
                       ge=0, 
                       description="Количество товара на складе (0 или больше)")
    category_id: int = Field(..., 
                             description="ID категории, к которой относится товар")










class Product(BaseModel):
    """
    Модель для ответа с данными товара.
    Используется в GET-запросах.
    """
    id: int = Field(..., 
                    description="Уникальный идентификатор товара")
    
    is_active: bool = Field(..., 
                            description="Активность товара")  # СОСТОЯНИЕ удален товар или нет. Т.е. по факту в БД товар остается.
    
    # нужен только тем моделям, которые мы собираемся заполнять из ORM-объектов(SQLAlchemy)
    # берёт значение из атрибута объекта и записывает его в соответствующее поле Pydantic-модели
    model_config = ConfigDict(from_attributes=True)  # беспечивает совместимость с ORM, позволяя преобразовывать данные из базы в JSON-ответы.




    # вот эти поля можно было бы унаследовать от ProductCreate -----> Product(ProductCreate)
    name: str = Field(..., 
                      description="Название товара")
    description: str | None = Field(None, 
                                    description="Описание товара")
    price: Decimal = Field(..., 
                           description="Цена товара в рублях", 
                           gt=0, 
                           decimal_places=2)
    image_url: str | None = Field(None, 
                                  description="URL изображения товара")
    stock: int = Field(..., 
                       description="Количество товара на складе")
    category_id: int = Field(..., 
                             description="ID категории")