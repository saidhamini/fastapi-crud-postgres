from fastapi import FastAPI,Depends
from models import Product
from database import SessionLocal,engine
import database_models
from sqlalchemy.orm import Session

app=FastAPI()

database_models.Base.metadata.create_all(bind=engine)

#declaring instance variable using constructor for without pydantic approach
# products=[
#     Product(1,"phone","buget phone",99,10)
# ]

#pydantic for listing all products
products=[
    Product(id=1,name="phone",description="buget phone",price=99,quantity=10),
    Product(id=2,name="laptop",description="buget laptop",price=150,quantity=10)

]

def db_init():
    db=SessionLocal()
    count=db.query(database_models.Product).count()
    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()

db_init()

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def greet():
    return "Welcome to backend coding tutorial "

@app.get("/products")
def get_all_products(db:Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    
    return db_products


@app.get("/product/{id}")
def get_product_by_id(id: int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product
    else:
        return "product not found"


#add product, get details from cilent(payload) product and give it to backend Product (default schema)
@app.post("/product")
def add_product(product:Product,db:Session=Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product


@app.put("/product")
def update_product(id:int,product:Product,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product added Successfully"
    
    else:
        return "NO product found"

@app.delete("/product")
def delete_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product removed"
    else:
        return "Not found"