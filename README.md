# HNKS25CNTT1_FastAPI_Session04_Ex01: Student Registration API

## Giới thiệu

Bài tập này yêu cầu xây dựng một API bằng FastAPI để xử lý chức năng đăng ký học viên mới. API sẽ nhận dữ liệu đăng ký từ client qua Request Body (dạng JSON) và sử dụng Pydantic BaseModel để kiểm tra, xác thực dữ liệu đầu vào theo các quy tắc đã định. Mục tiêu là đảm bảo dữ liệu hợp lệ trước khi xử lý, tránh lỗi hệ thống do dữ liệu sai.

## Chức năng đã làm

*   **API POST /students/register**: Endpoint để đăng ký học viên mới.
*   **Kiểm tra dữ liệu đầu vào bằng Pydantic**:
    *   `full_name`: Không được để trống, tối thiểu 3 ký tự, tự động chuẩn hóa sang định dạng Title Case.
    *   `email`: Phải đúng định dạng email, tự động chuẩn hóa sang chữ thường.
    *   `age`: Phải là số nguyên, tuổi từ 15 đến 60.
    *   `phone`: Chỉ được chứa chữ số, độ dài từ 10 đến 11 số.
    *   `course`: Bắt buộc.
    *   `note`: Không bắt buộc, nếu có thì không quá 200 ký tự, tự động chuẩn hóa sang chữ thường.
*   **Xử lý lỗi**: FastAPI tự động trả về lỗi validation (HTTP 422 Unprocessable Entity) với thông báo rõ ràng khi dữ liệu không hợp lệ.
*   **Phản hồi thành công**: Trả về thông báo thành công cùng dữ liệu học viên đã đăng ký.
*   **Yêu cầu sáng tạo thêm**:
    *   Tự động chuẩn hóa một số trường dữ liệu (`full_name`, `email`, `note`).
    *   Tự động tạo và trả về một mã đăng ký duy nhất (`registration_code`) khi đăng ký thành công.

## Hướng dẫn chạy chương trình

1.  **Cài đặt các thư viện cần thiết:**
    ```bash
pip install fastapi uvicorn pydantic
    ```

2.  **Lưu mã nguồn:**
    Lưu nội dung của file `main.py` vào một file có tên `main.py` trong thư mục gốc của dự án.

3.  **Khởi động Uvicorn server:**
    Mở terminal trong thư mục chứa `main.py` và chạy lệnh sau:
    ```bash
uvicorn main:app --reload
    ```
    (Tùy chọn `--reload` sẽ tự động tải lại server khi có thay đổi trong mã nguồn).

4.  **Truy cập API:**
    *   Mở trình duyệt và truy cập `http://127.0.0.1:8000/docs` để xem tài liệu API tương tác (Swagger UI).
    *   Sử dụng công cụ như Postman, Insomnia hoặc Swagger UI để gửi yêu cầu POST đến `/students/register`.

    **Ví dụ Request Body hợp lệ:**
    ```json
{
  "full_name": "nguyen van a",
  "email": "VANa@example.com",
  "age": 20,
  "phone": "0987654321",
  "course": "python",
  "note": "muon hoc lop buoi toi"
}
    ```

    **Ví dụ Response Body thành công:**
    ```json
{
  "message": "Đăng ký học viên thành công",
  "data": {
    "full_name": "Nguyen Van A",
    "email": "vana@example.com",
    "age": 20,
    "phone": "0987654321",
    "course": "python",
    "note": "muon hoc lop buoi toi",
    "registration_code": "..."
  }
}
    ```

    **Ví dụ Request Body không hợp lệ (ví dụ: tuổi dưới 15):**
    ```json
{
  "full_name": "Nguyen Van B",
  "email": "vanb@example.com",
  "age": 10,
  "phone": "0912345678",
  "course": "java"
}
    ```

    **Ví dụ Response Body lỗi validation (FastAPI tự động):**
    ```json
{
  "detail": [
    {
      "loc": [
        "body",
        "age"
      ],
      "msg": "ensure this value is greater than or equal to 15",
      "type": "value_error.number.not_ge",
      "ctx": {
        "limit_value": 15
      }
    }
  ]
}
    ```