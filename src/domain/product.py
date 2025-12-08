# src/domain/product.py

class Product:
    def __init__(self, id: int, name: str, price: float, category: int):
        self.id = id
        self.name = name
        self.price = price
        self.category_id = category