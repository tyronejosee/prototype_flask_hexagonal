from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ProductRequestDto:
    name: str
    description: str
    price: float
    category: str
    stock: int
