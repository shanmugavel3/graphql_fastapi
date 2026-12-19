import strawberry
from graphql import GraphQLError

from models import (
    Product,
    ProductInput,
    ProductUpdateInput
)

from database import products, generate_id


# ==============================
# QUERY - READ OPERATIONS
# ==============================

@strawberry.type
class Query:

    # Get all products

    @strawberry.field
    def products(self) -> list[Product]:
        return products


    # Get product by ID

    @strawberry.field
    def product(self, id: int) -> Product | None:

        for product in products:

            if product.id == id:
                return product

        return None


# ==============================
# MUTATION - WRITE OPERATIONS
# ==============================

@strawberry.type
class Mutation:

    # Create product

    @strawberry.mutation
    def create_product(
        self,
        data: ProductInput
    ) -> Product:

        if data.price < 0 or data.stock < 0:
            raise GraphQLError(
                "Price and stock cannot be negative"
            )

        new_product = Product(
            id=generate_id(),
            name=data.name,
            price=data.price,
            stock=data.stock
        )

        products.append(new_product)

        return new_product


    # Update product

    @strawberry.mutation
    def update_product(
        self,
        id: int,
        data: ProductUpdateInput
    ) -> Product:

        if data.price is not None and data.price < 0:
            raise GraphQLError("Invalid price")

        if data.stock is not None and data.stock < 0:
            raise GraphQLError("Invalid stock")

        for product in products:

            if product.id == id:

                if data.name is not None:
                    product.name = data.name

                if data.price is not None:
                    product.price = data.price

                if data.stock is not None:
                    product.stock = data.stock

                return product

        raise GraphQLError("Product not found")


    # Delete product

    @strawberry.mutation
    def delete_product(self, id: int) -> bool:

        for product in products:

            if product.id == id:

                products.remove(product)

                return True

        return False


# ==============================
# GRAPHQL SCHEMA
# ==============================

schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)