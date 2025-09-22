from src.modules.catalog.application.dtos.product_dto import ProductRequestDto
from src.modules.catalog.domain.entities.product import Product
from src.modules.catalog.ports.outbound.product_repository import ProductRepositoryPort


class CreateProductUseCase:

    def __init__(self, product_repository: ProductRepositoryPort) -> None:
        self._product_repository = product_repository

    def execute(self, request: ProductRequestDto) -> Product:
        product = Product(
            name=request.name,
            description=request.description,
            price=request.price,
            category=request.category,
            stock=request.stock,
        )
        return self._product_repository.create(product)
