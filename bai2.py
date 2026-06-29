from fastapi import FastAPI

app = FastAPI()


student = [
    {
        "id": 1,
        "name": "An"
    },
    {
        "id": 2,
        "name": "Binh"
    },
    {
        "id": 3,
        "name": "Cuong"
    },
]


@app.get("/student")
def get_student():
    return student


"""
Gọi GET /students thì bị lỗi 404 Not Found.
Gọi GET /student thì API có chạy nhưng chỉ trả về một sinh viên.
Endpoint đang đặt tên chưa đúng với ý nghĩa nghiệp vụ.
API chưa trả về toàn bộ danh sách sinh viên theo yêu cầu.

Sau khi sửa:
Endpoint được đổi thành GET /students => Gọi API là sẽ lấy được toàn bộ danh sách sinh viên.
Trả về trực tiếp danh sách students.
"""