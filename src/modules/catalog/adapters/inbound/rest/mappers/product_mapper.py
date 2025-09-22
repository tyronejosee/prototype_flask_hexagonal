from src.modules.catalog.adapters.outbound.models.product_model import ProductModel
from src.modules.catalog.domain.entities.product import Product


class ProductMapper:
    @staticmethod
    def to_domain(model: ProductModel) -> Product:
        return Product(
            id=model.id,
            name=model.name,
            description=model.description,
            price=model.price,
            category=model.category,
            stock=model.stock,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(entity: Product) -> ProductModel:
        return ProductModel(
            id=entity.id,
            name=entity.name,
            description=entity.description,
            price=entity.price,
            category=entity.category,
            stock=entity.stock,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )
