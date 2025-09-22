from abc import ABC, abstractmethod

from src.modules.catalog.domain.entities.product import Product


class ProductRepositoryPort(ABC):

    @abstractmethod
    def create(self, product: Product) -> Product: ...

    @abstractmethod
    def get_by_id(self, product_id: str) -> Product: ...

    @abstractmethod
    def get_all(
        self, category: str | None = None, limit: int = 100, offset: int = 0
    ) -> list[Product]: ...

    @abstractmethod
    def update(self, product: Product) -> Product: ...

    @abstractmethod
    def delete(self, product_id: str) -> bool: ...

    @abstractmethod
    def exists(self, product_id: str) -> bool: ...
