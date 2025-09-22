from typing import override

from sqlalchemy.exc import SQLAlchemyError

from src.modules.catalog.domain.entities.product import Product
from src.modules.catalog.domain.exceptions import (
    ProductDomainError,
    ProductNotFoundError,
)
from src.modules.catalog.ports.outbound.product_repository import ProductRepositoryPort
from src.modules.catalog.adapters.inbound.rest.mappers.product_mapper import (
    ProductMapper,
)
from src.modules.catalog.adapters.outbound.models.product_model import ProductModel
from src.config.database import db


class ProductRepository(ProductRepositoryPort):

    @override
    def create(self, product: Product) -> Product:
        try:
            model = ProductMapper.to_model(product)
            db.session.add(model)
            db.session.commit()
            return ProductMapper.to_domain(model)
        except SQLAlchemyError as e:
            db.session.rollback()
            raise ProductDomainError(f"Error creating product: {str(e)}")

    @override
    def get_by_id(self, product_id: str) -> Product:
        try:
            model = ProductModel.query.get(product_id)
            if not model:
                raise ProductNotFoundError(f"Product with id {product_id} not found")
            return ProductMapper.to_domain(model)
        except SQLAlchemyError as e:
            raise ProductDomainError(f"Error getting product by id: {str(e)}")

    @override
    def get_all(
        self, category: str | None = None, limit: int = 100, offset: int = 0
    ) -> list[Product]:
        try:
            query = ProductModel.query

            if category:
                query = query.filter(ProductModel.category == category)

            models = query.limit(limit).offset(offset).all()
            return [ProductMapper.to_domain(model) for model in models]
        except SQLAlchemyError as e:
            raise ProductDomainError(f"Error getting products: {str(e)}")

    @override
    def update(self, product: Product) -> Product:
        try:
            model = ProductModel.query.get(product.id)
            if not model:
                raise ProductNotFoundError(f"Product with id {product.id} not found")

            model.update_from_domain(product)
            db.session.commit()
            return ProductMapper.to_domain(model)
        except SQLAlchemyError as e:
            db.session.rollback()
            raise ProductDomainError(f"Error updating product: {str(e)}")

    @override
    def delete(self, product_id: str) -> bool:
        try:
            model = ProductModel.query.get(product_id)
            if not model:
                raise ProductNotFoundError(f"Product with id {product_id} not found")

            db.session.delete(model)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            raise ProductDomainError(f"Error deleting product: {str(e)}")

    @override
    def exists(self, product_id: str) -> bool:
        try:
            return (
                ProductModel.query.filter(ProductModel.id == product_id).first()
                is not None
            )
        except SQLAlchemyError as e:
            raise ProductDomainError(f"Error checking product existence: {str(e)}")
