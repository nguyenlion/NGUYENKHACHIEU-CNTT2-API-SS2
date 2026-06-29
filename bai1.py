# sửa: đổi getStudents thành students theo chuẩn RESTful
# Đồng thời, trả về trực tiếp list 'students' thay vì ép kiểu string và nối chuỗi
# việc này giúp FastAPI tự động serialize dữ liệu thành JSON array chuẩn để Frontend hiển thị được ngay

from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students