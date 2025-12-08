# src/domain/i_product_repository.py
from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.product import Product

class IProductRepository(ABC):
    """Interfaz (Contrato) para cualquier repositorio de Productos."""
    
    @abstractmethod
    def get_all(self) -> List[Product]:
        """Recupera todos los productos."""
        pass

    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[Product]:
        """Recupera un producto por su ID."""
        pass

    @abstractmethod
    def save(self, product: Product) -> Product:
        """Guarda o actualiza un producto en el sistema."""
        pass