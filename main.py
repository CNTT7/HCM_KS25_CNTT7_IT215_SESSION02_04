from fastapi import FastAPI

app = FastAPI()

# Danh sách dữ liệu sách giả lập (có chứa các bẫy dữ liệu)
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},               # Bẫy dữ liệu: Thiếu quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2} # Bẫy dữ liệu: Quantity âm
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    
    for book in books:
        # Bẫy dữ liệu 1: Sách bị thiếu trường quantity -> Bỏ qua
        if "quantity" not in book:
            continue
            
        # Bẫy dữ liệu 2: Sách có quantity âm (dữ liệu không hợp lệ) -> Bỏ qua
        if book["quantity"] < 0:
            continue
            
        # Quy tắc nghiệp vụ: quantity <= 5 thì xem là sắp hết hàng
        if book["quantity"] <= 5:
            low_stock_books.append(book)
            
    # Ràng buộc: Nếu không có sách nào sắp hết hàng
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    # Trả về kết quả thành công đúng cấu trúc yêu cầu
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }