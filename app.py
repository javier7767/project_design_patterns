from flask import Flask
from flask_restful import Api

# Importaciones de Recursos (API/Controller)
from src.api.products import ProductsResource 
from src.api.auth import AuthenticationResource 
from src.api.categories import CategoriesResource
from src.api.favorites import FavoritesResource

# Importación de la Capa de Infraestructura (Repository)
from src.infrastructure.json_product_repository import JsonProductRepository 

# Importación de la Capa de Servicio (Service)
from src.domain.service.product_service import ProductService # <-- ¡Nuevo!

app = Flask(__name__)
api = Api(app)

# =======================================================
# 1. Creación e Inyección de Dependencias 
# =======================================================

# 1.1. Crear la instancia del Repositorio. 
product_repository = JsonProductRepository()

# 1.2. Crear la instancia del Service, inyectando el Repositorio.
product_service = ProductService(repository=product_repository) 

# =======================================================

api.add_resource( AuthenticationResource,'/auth')

# 2. Inyectar la instancia del Service en ProductsResource.
#    El ProductsResource ahora espera 'service', no 'repository'.
api.add_resource(ProductsResource, '/products', '/products/<int:product_id>', 
                 resource_class_kwargs={'service': product_service}) # <-- ¡Cambiado!

api.add_resource(CategoriesResource, '/categories', '/categories/<int:category_id>')

api.add_resource(FavoritesResource, '/favorites')

if __name__ == '__main__':
    app.run(debug=True)