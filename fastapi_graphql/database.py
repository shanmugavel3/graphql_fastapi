from models import Product


products = [
    Product(
        id=1,
        name="Laptop",
        price=50000,
        stock=20
    ),
    Product(
        id=2,
        name="Mobile",
        price=25000,
        stock=50
    ),
    Product(
        id=3,
        name="Keyboard",
        price=1500,
        stock=30
    )
]

next_id = 4


def generate_id() -> int:
    global next_id

    product_id = next_id
    next_id += 1

    return product_id