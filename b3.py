# Input của bài toán
# Dữ liệu gốc: Danh sách sản phẩm cố định products (gồm các trường: id, name, price).
# Dữ liệu đầu vào từ Client (Query Parameters):
# keyword (kiểu str, không bắt buộc, mặc định là None): Từ khóa tìm kiếm theo tên sản phẩm.
# max_price (kiểu float, không bắt buộc, mặc định là None): Mức giá tối đa để lọc sản phẩm.
# 2. Output mong muốn
# Trường hợp hợp lệ: Trả về một danh sách JSON chứa các sản phẩm thỏa mãn đồng thời các điều kiện lọc (hoặc toàn bộ danh sách nếu không truyền tham số).
# Trường hợp lỗi (Bẫy dữ liệu): Trả về HTTP Status Code 400 Bad Request kèm thông báo lỗi cụ thể ở định dạng JSON: {"detail": "max_price không được âm"} nếu max_price < 0.

from fastapi import FastAPI, HTTPException

app = FastAPI()
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(keyword: str | None = None, max_price: float | None = None):
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không được âm")
    filtered_products = products
    if keyword is not None:
        filtered_products = [
            p for p in filtered_products 
            if keyword.lower() in p["name"].lower()
        ]
    if max_price is not None:
        filtered_products = [
            p for p in filtered_products 
            if p["price"] <= max_price
        ]
    return filtered_products