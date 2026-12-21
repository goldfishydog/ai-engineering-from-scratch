# API Troubleshooter

## 1. HTTP 401 – Unauthorized
- Nguyên nhân: API key bị thiếu, sai hoặc không hợp lệ.
- Cách xử lý:
  - Kiểm tra biến môi trường ANTHROPIC_API_KEY.
  - Kiểm tra API key trong Console.
  - Không ghi API key trực tiếp trong source code.

## 2. HTTP 429 – Rate Limit
- Nguyên nhân: Gửi quá nhiều request hoặc vượt hạn mức sử dụng.
- Cách xử lý:
  - Chờ trước khi gửi request tiếp theo.
  - Sử dụng exponential backoff.
  - Kiểm tra hạn mức tài khoản.

## 3. HTTP 500 – Internal Server Error
- Nguyên nhân: Server gặp lỗi nội bộ.
- Cách xử lý:
  - Thử lại sau một khoảng thời gian.
  - Kiểm tra trạng thái dịch vụ API.
  - Ghi log để phục vụ debug.

## 4. Best Practices
- Lưu API key trong environment variables hoặc file .env.
- Thêm .env vào .gitignore.
- Không commit hoặc chia sẻ API key.
- Kiểm tra HTTP status code và nội dung lỗi.
