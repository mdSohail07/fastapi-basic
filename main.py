from  fastapi import FastAPI 
from mockdata import products
from dtos import productDTO 

app  = FastAPI()

@app.get("/")
def home():
    return "welcome to fastapi series  !"


@app.get("/contact")
def contact():
    return " contact us at asny time "

@app.get("/products")
def get_products():
    return products


@app.get("/product/{product_id}")
def get_one_product(product_id:int):

    for oneProduct in products:
        if oneProduct.get("id") == product_id:
            return oneProduct

        
    return {
        "error": "product not found"
    }

@app.post("/create_product")
def create_product(product_data:productDTO):
    product_data = product_data.model_dump()
    products.append(product_data)
    return {
        "status": "product  created successfuly..." ,"data":products
    }

@app.put("/update_product/{product_id}")
def update_product(product_id: int, product_data: productDTO):

    for index, product in enumerate(products):
        if product["id"] == product_id:
            products[index] = product_data.model_dump()

            return {
                "status": "product updated successfully",
                "data": products[index]
            }


@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):

    for index, product in enumerate(products):
        if product["id"] == product_id:
            deleted_product = products.pop(index)

            return {
                "status": "product deleted successfully",
                "data": deleted_product
            }