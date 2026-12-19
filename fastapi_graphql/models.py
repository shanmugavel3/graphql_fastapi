
import strawberry


@strawberry.type
class Product:
    id: int
    name: str
    price: float
    stock: int


@strawberry.input
class ProductInput:
    name: str
    price: float
    stock: int


@strawberry.input
class ProductUpdateInput:
    name: str | None = None
    price: float | None = None
    stock: int | None = None