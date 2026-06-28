
# Input của bài toán là gì?

# Danh sách sinh viên ban đầu (students) gồm các trường thông tin: id (int), name (str), và status (str).

# Output mong muốn là gì?

# Một JSON Object chứa cấu trúc rõ ràng bao gồm: message (thông báo) và data (mảng/danh sách các sinh viên thỏa mãn điều kiện).

# Điều kiện nào dùng để xác định sinh viên đang học?

# Sinh viên có thuộc tính status == "active".

# Các bước xử lý API GET /students/active:

# Bước 1: Tiếp nhận HTTP GET Request gửi tới endpoint /students/active.

# Bước 2: Khởi tạo một danh sách rỗng để chứa kết quả lọc.

# Bước 3: Duyệt qua từng sinh viên trong danh sách dữ liệu gốc (students). Nếu sinh viên nào có status == "active", thêm sinh viên đó vào danh sách kết quả.

# Bước 4: Kiểm tra danh sách kết quả sau khi lọc:

# Nếu danh sách rỗng (không có sinh viên nào active), trả về message: "Không có sinh viên đang học" và data: [].

# Nếu có dữ liệu, trả về message: "Danh sách sinh viên đang học" kèm mảng dữ liệu tương ứng.

from fastapi import FastAPI
app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_student():
    active_student = [item for item in students if item["status"] == "active"]

    if not active_student:
        return {
    "message": "Không có sinh viên đang học",
    "data": []
    }
    return {
        "message": "Lấy danh sách sinh viên đang học thành công",
        "data": active_student
    }


print(get_active_student())