# Dự án Tự động hóa & Tích hợp ERP với Odoo

Dự án này ứng dụng hệ sinh thái Odoo (Mã nguồn mở) để đóng vai trò trung tâm quản lý dữ liệu, ghi nhận thông báo nội bộ và giao tiếp với các API bên ngoài.

## 1. Cài đặt Hệ thống (Docker)

Hệ thống yêu cầu có Docker Desktop chạy trên máy tính.
1. Mở Command Prompt tại thư mục dự án.
2. Khởi động Odoo và PostgreSQL:
   ```bash
   docker compose up -d
   ```
3. Truy cập vào **http://localhost:8069** bằng trình duyệt Web.
4. Ở màn hình khởi tạo Database đầu tiên, hãy điền:
   - **Database Name:** `my_smart_farm`
   - **Email:** (Email của bạn - ví dụ: `admin@example.com`)
   - **Password:** (Mật khẩu của bạn - ví dụ: `admin`)
5. Bấm `Create Database` và đợi hệ thống cài đặt.

## 2. Kịch bản Tự động hóa (Python)

Dự án đi kèm 3 kịch bản Python mẫu, tương tác với Odoo qua chuẩn XML-RPC API:

- `odoo_1_gps.py`: Cập nhật vị trí GPS từ điện thoại của bạn vào mục Ghi chú của hệ thống Odoo.
- `odoo_2_message.py`: Tự động gửi các thông báo nhắc nhở nội bộ vào hệ thống (ví dụ: nhắc lịch làm việc, lịch tưới tiêu).
- `odoo_3_weather.py`: Gọi trực tiếp API thời tiết (Open-Meteo) để lấy thông tin nhiệt độ, sức gió ngoài trời và ghi log tự động vào Odoo.

## 3. Cách chạy kịch bản

1. Mở file `odoo_config.py` và đảm bảo bạn điền đúng `Email` và `Password` đã tạo ở bước trên.
2. Cài đặt thư viện phụ trợ:
   ```bash
   pip install -r requirements.txt
   ```
3. Chạy thử một kịch bản (ví dụ gọi thời tiết):
   ```bash
   python odoo_3_weather.py
   ```
   Sau đó mở giao diện Web của Odoo lên để kiểm tra tin nhắn mới!
