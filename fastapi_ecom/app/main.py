from fastapi import FastAPI, HTTPException, Path, Query
from service.products import get_all_products
from schema.product import Product


app=FastAPI()

@app.get("/")
def root():
    return {"message":"Hello World"}



# @app.get("/products/{id}")
# def get_products(id:int):
#     products=["laptop","mouse","keyboard","monitor"]
#     return products[id] if products[id] else HTTPException(status_code=404,detail="Product not found")


# @app.get("/products")
# def get_products():
#     return get_all_products()

@app.get("/products")
def list_products(name:str = Query(
    default=None,
    min_length=1,
    max_length=50,
    description="Search by product name(case Incensitive)"),

    sort_by_price:bool=Query(default=False, description="Sort products by price"),

    order: str=Query(default="acs", description="Sort order when sort_by_price=True(asc, desc)"),

    limit: int =  Query(
        default=10,
        ge=1,
        le=100,
        description="limit of items to return ",
    ),
    
    offset: int =  Query(
        default=0,
        ge=0,
        description="Pagination offset ",
    ),



 ):

    products=get_all_products()

    total = len(products)

    if name: 
        needle=name.strip().lower()
        products= [p for p in products if needle in p.get("name","").lower()]


        if not products:
            raise HTTPException(status_code=404, detail=f"No products found with matching name={name}")
        
        if sort_by_price:
            reverse= order == "desc"
            products=sorted(products, key=lambda p:p.get("price", 0), reverse=reverse)
        
        total=len(products)

    products=products[offset:offset + limit]

    return {"total":total, "limit" :limit,   "items": products}

    

@app.get("/products/{product_id}")
def get_product_by_id(product_id:str=Path(
    ..., 
    min_length=36, 
    max_length=36, 
    description="UUID of the products",
    examples=["123e4567-e89b-12d3-a456-426614174000"]
    )
    ):


    products=get_all_products()
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not Found!")    
     



@app.post("/products", status_code=201)
def create_product(product: Product):
    return product     
