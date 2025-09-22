from src.modules.catalog.adapters.inbound.rest.controllers.product_controller import (
    ProductController,
)
from src.modules.catalog.adapters.outbound.repositories.product_repository import (
    ProductRepository,
)
from src.modules.catalog.application.use_cases.create_product_use_case import (
    CreateProductUseCase,
)
from src.modules.catalog.application.use_cases.delete_product_use_case import (
    DeleteProductUseCase,
)
from src.modules.catalog.application.use_cases.get_product_use_case import (
    GetProductUseCase,
)
from src.modules.catalog.application.use_cases.list_products_use_case import (
    ListProductsUseCase,
)


def build_containers() -> dict:
    """Build containers."""
    # Repositories
    product_repository = ProductRepository()

    # Use cases
    create_product_uc = CreateProductUseCase(product_repository)
    get_product_uc = GetProductUseCase(product_repository)
    list_products_uc = ListProductsUseCase(product_repository)
    delete_product_uc = DeleteProductUseCase(product_repository)

    # Controllers
    product_controller = ProductController(
        create_product_use_case=create_product_uc,
        get_product_use_case=get_product_uc,
        list_products_use_case=list_products_uc,
        delete_product_use_case=delete_product_uc,
    )

    return {
        "controllers": {
            "product_controller": product_controller,
        }
    }
