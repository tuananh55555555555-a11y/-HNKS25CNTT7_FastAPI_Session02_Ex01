from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }
    
"""
Khi gọi GET /products/1, vì sao API trả về 404 Not Found?
=> Vì FastAPI hiểu "/products/product_id" là một đường dẫn cố định 
   Đi tìm chính xác endpoint có URL là "/products/product_id" chứ không hiểu 
   "product_id" là một biến số, dẫn đến việc truyền số 1 vào không khớp với route nào và trả về 404.

Dòng code nào đang khai báo sai Path Parameter?
=> Dòng code số 9: @app.get("/products/product_id")

Vì sao /products/product_id không phải là Path Parameter?
=> Vì nó thiếu cặp dấu ngoặc nhọn {}

Endpoint đúng cần sửa thành gì?
=> @app.get("/products/{product_id}")
"""
