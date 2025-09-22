from src.modules.catalog.ports.outbound.product_repository import ProductRepositoryPort


class DeleteProductUseCase:

    def __init__(self, product_repository: ProductRepositoryPort) -> None:
        self._product_repository = product_repository

    def execute(self, product_id: str) -> bool:
        return self._product_repository.delete(product_id)
