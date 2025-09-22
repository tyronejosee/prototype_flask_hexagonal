from src.modules.catalog.domain.entities.product import Product
from src.modules.catalog.domain.exceptions import ProductDomainError
from src.modules.catalog.ports.outbound.product_repository import ProductRepositoryPort


class ListProductsUseCase:

    def __init__(self, product_repository: ProductRepositoryPort) -> None:
        self._product_repository = product_repository

    def execute(
        self, category: str | None = None, limit: int = 100, offset: int = 0
    ) -> list[Product]:
        if limit <= 0:
            raise ProductDomainError("Limit must be greater than or equal to 0")
        if limit > 1000:
            raise ProductDomainError("Limit cannot exceed 1000")
        if offset < 0:
            raise ProductDomainError("Offset must be greater than or equal to 0")

        return self._product_repository.get_all(
            category=category, limit=limit, offset=offset
        )
