from fastapi import FastAPI, HTTPException
from strawberry.fastapi import GraphQLRouter

from schema import schema
from database import products

app = FastAPI(
    title="GraphQL Product API",
    version="1.0.0"
)


# GraphQL Router

graphql_app = GraphQLRouter(schema)

app.include_router(
    graphql_app,
    prefix="/graphql"
)


# Home endpoint

@app.get("/")
def home():
    return {
        "message": "GraphQL Product API is running"
    }


# Existing REST endpoint

@app.get("/products")
def get_products():
    return products


# Existing REST endpoint - Get by ID

@app.get("/products/{product_id}")
def get_product(product_id: int):

    for product in products:

        if product.id == product_id:
            return product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


# REST API Version 1

@app.get("/api/v1/products")
def get_products_v1():

    return [
        {
            "id": product.id,
            "name": product.name,
            "price": product.price
        }
        for product in products
    ]


# REST API Version 2

@app.get("/api/v2/products")
def get_products_v2():

    return [
        {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "currency": "INR",
            "available": product.stock > 0
        }
        for product in products
    ]