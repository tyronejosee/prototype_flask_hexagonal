from dataclasses import dataclass
from datetime import datetime
from datetime import timezone

from src.modules.catalog.domain.exceptions import ProductDomainError


@dataclass
class Product:
    name: str
    description: str
    price: float
    category: str
    stock: int
    id: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    def __post_init__(self) -> None:
        if self.created_at is None:
            self.created_at = datetime.now(timezone.utc)
        self.updated_at = datetime.now(timezone.utc)

        self._validate()

    def _validate(self) -> None:
        if self.name is None or len(self.name.strip()) == 0:
            raise ProductDomainError("Product name cannot be empty")
        if self.description is None or len(self.description.strip()) == 0:
            raise ProductDomainError("Product description cannot be empty")
        if self.price <= 0:
            raise ProductDomainError("Product price must be greater than 0")
        if self.category is None or len(self.category.strip()) == 0:
            raise ProductDomainError("Product category cannot be empty")
        if self.stock < 0:
            raise ProductDomainError("Product stock cannot be negative")

    def is_available(self) -> bool:
        return self.stock > 0
