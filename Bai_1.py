from fastapi import FastAPI
from typing import List

app = FastAPI()

# Dữ liệu mẫu
students = ["An", "Binh", "Cuong"]

# (1) Đổi endpoint sang chuẩn RESTful: sử dụng danh từ số nhiều
@app.get("/students")
def get_students():
    # (2) Trả về trực tiếp list, FastAPI sẽ tự động convert sang JSON Array []
    # (3) Không sử dụng string concat để đảm bảo tính cấu trúc của dữ liệu
    return students