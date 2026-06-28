from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    # Trả về trực tiếp list Python, FastAPI sẽ tự động chuyển thành JSON array chuẩn
    return students
