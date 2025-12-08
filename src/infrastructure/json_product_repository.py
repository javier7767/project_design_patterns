# src/infrastructure/json_product_repository.py
import json
from typing import List, Optional
from src.domain.product import Product
from src.domain.i_product_repository import IProductRepository

# Constante para la ruta del archivo
DB_PATH = 'db.json'

class JsonProductRepository(IProductRepository):
    
    def __init__(self):
        # NOTA: En la arquitectura final, esta clase no debería cargar todo al inicio,
        # pero mantenemos esta lógica temporalmente para igualar el comportamiento del código monolítico.
        self._products = self._load_data()

    def _load_data(self) -> List[Product]:
        """Carga los datos del JSON y los convierte a objetos Product."""
        try:
            with open(DB_PATH, 'r') as file:
                data = json.load(file)
                # Convertir los diccionarios a objetos Product
                return [Product(**p) for p in data.get('products', [])]
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []

    def _save_data(self):
        """Guarda los datos actuales en el archivo JSON."""
        # Convertir los objetos Product de vuelta a diccionarios
        data_to_save = [p.__dict__ for p in self._products]
        
        # Necesitamos cargar el resto del db.json (categories, etc.)
        # para no perderlo al guardar solo 'products'. 
        full_data = {}
        try:
            with open(DB_PATH, 'r') as file:
                full_data = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            pass # Si falla, usamos un diccionario vacío
            
        full_data['products'] = data_to_save
        
        with open(DB_PATH, 'w') as file:
            json.dump(full_data, file, indent=4)

    def get_all(self) -> List[Product]:
        return self._products

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return next((p for p in self._products if p.id == product_id), None)

    def save(self, product: Product) -> Product:
        # Lógica básica para añadir o actualizar
        if product.id not in [p.id for p in self._products]:
            # Asignar un nuevo ID (simulación)
            product.id = max([p.id for p in self._products] or [0]) + 1
            self._products.append(product)
        else:
            # Reemplazar el producto existente
            index = next((i for i, p in enumerate(self._products) if p.id == product.id), -1)
            if index != -1:
                self._products[index] = product
        
        self._save_data()
        return product