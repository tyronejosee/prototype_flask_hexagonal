from src.modules.catalog.domain.entities.product import Product
from src.modules.catalog.ports.outbound.product_repository import ProductRepositoryPort


class GetProductUseCase:

    def __init__(self, product_repository: ProductRepositoryPort) -> None:
        self._product_repository = product_repository

    def execute(self, product_id: str) -> Product:
        return self._product_repository.get_by_id(product_id)
