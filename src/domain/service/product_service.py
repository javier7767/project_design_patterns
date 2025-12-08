# src/domain/service/product_service.py

from typing import List, Optional
from src.domain.product import Product
from src.domain.i_product_repository import IProductRepository 
# Funciones y Clases auxiliares para la lógica de negocio
def is_valid_token(token: Optional[str]) -> bool:
    """Verifica si el token de autorización es válido."""
    return token == 'Bearer abcd1234' 

class UnauthorizedError(Exception):
    pass

class ProductService:
    def __init__(self, repository: IProductRepository):
        # El Service depende del Repositorio (Inyección)
        self.repository = repository
        
    def get_all_products(self, token: Optional[str], category_filter: Optional[str]) -> List[Product]:
        """Recupera y filtra productos, aplicando la validación de seguridad."""
        if not token or not is_valid_token(token):
            raise UnauthorizedError("Unauthorized access: Invalid or missing token.")
            
        all_products = self.repository.get_all()
        
        if category_filter:
            # Lógica de Filtrado de Negocio
            filtered_products = [
                p for p in all_products 
                if p.category == category_filter # Ajusta el atributo 'category' si es necesario
            ]
            return filtered_products
            
        return all_products

    def get_product_by_id(self, token: Optional[str], product_id: int) -> Optional[Product]:
        """Recupera un producto individual con validación de seguridad."""
        if not token or not is_valid_token(token):
            raise UnauthorizedError("Unauthorized access: Invalid or missing token.")

        return self.repository.get_by_id(product_id)

    def create_product(self, token: Optional[str], product: Product) -> Product:
        """Guarda un nuevo producto con validación de seguridad."""
        if not token or not is_valid_token(token):
            raise UnauthorizedError("Unauthorized access: Invalid or missing token.")
        
        # Aquí podría ir lógica de negocio adicional (ej. límite de precio)
        return self.repository.save(product)
    