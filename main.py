from fastapi import FastAPI
from models import Product

app=FastAPI()

#declaring instance variable using constructor for without pydantic approach
# products=[
#     Product(1,"phone","buget phone",99,10)
# ]

#pydantic for listing all products
products=[
    Product(id=1,name="phone",description="buget phone",price=99,quantity=10),
    Product(id=2,name="laptop",description="buget laptop",price=150,quantity=10)

]

@app.get("/")
def greet():
    return "Welcome to backend coding tutorial "

@app.get("/products")
def get_all_products():
    #db_connection
    #query
    return products


#Return only first product from list, what about second product
@app.get("/product")
def get_product_by_id(id :int):
    return products[0]

# @app.get("/product/{id}")
# def get_product_by_id(id :int):
#     return products[id]

#if id not present in list
@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product

        else:
            return "product not found"


#add product, get details from cilent(payload) product and give it to backend Product (default schema)
@app.post("/product")
def add_product(product : Product):
    products.append(product)
    return product


@app.put("/product")
def update_product(id:int,product:Product):
    for i in range(len(products)):
        if products[i].id ==id:
            products[i]=product
            return "Product added Successfully"

    return "NO product found"

@app.delete("/product")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[i]
            return "Product removed"

    return "Not found"