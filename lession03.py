from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel , Field
app=FastAPI()
products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
orders_db = []
class ProductDxD(BaseModel):
    product_id: int =Field(...,gt=0)
    quantity: int =Field(...,gt=0)
@app.post("/orders",status_code=status.HTTP_201_CREATED)
def post_orders(product_data:ProductDxD):
    flag=None
    for item in products_db:
        if item["id"]==product_data.product_id:
            flag=item
            break
    if flag is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Products not found")
    if product_data.quantity<=0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Sản phẩm không đủ số lượng trong kho")
    if product_data.quantity>flag["stock"]:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Số lượng mua phải lớn hơn 0")
    flag["stock"]-=product_data.quantity
    new_order_db={
        "id":len(orders_db)+1,
        "product_id":product_data.product_id,
        "quantity":product_data.quantity,
        "total_price":flag["price"]*product_data.quantity
    }
    orders_db.append(new_order_db)
    return new_order_db
