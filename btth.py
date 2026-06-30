from fastapi import FastAPI,HTTPException,status,Path
from pydantic import BaseModel

app = FastAPI()

class Product(BaseModel):
    id:int
    name:str
    price:int

products = [

    {"id": 1, "name": "Keyboard", "price": 500000},

    {"id": 2, "name": "Mouse", "price": 300000}

]

@app.post("/products",tags=["Them san pham"])

def add_products(add_product:Product):
    if add_product.name=="":
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail= "Ten khong duoc de trong"
        )
    if add_product.price<=0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail= "Gia can la mot so nguyen duong"
        )
    products.append(add_product)
    raise HTTPException(
        status_code= status.HTTP_201_CREATED,
        detail="Thêm thành công sản phẩm mới"
    )

@app.get("/products",tags=["Lay tat ca san pham"])
def show_all():
    return{
        "messege": "Danh sach san pham",
        "data":products
    }

@app.delete("/products/{product_id}",tags=["Xoa san pham"])
def remove_prodcuct(product_id:int = Path(...)):
    for i in products:
        if product_id == i["id"]:
            products.pop(products.index(i))
            return{
                "messege": "Xóa thành công"
            }
    else:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "Product not found"
        )
