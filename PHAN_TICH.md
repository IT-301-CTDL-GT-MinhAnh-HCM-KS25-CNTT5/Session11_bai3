# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem các mẫu in | Không cần nhập | Hiển thị danh sách mẫu in có sẵn | Danh sách rỗng nếu chưa có mẫu |
| Thêm mẫu in | Chuỗi (`str`) | `Đã thêm mẫu: <mẫu>` | Mẫu rỗng hoặc dài hơn 200 ký tự; ngoặc không khớp; ngoặc chưa đóng; dấu đóng không có dấu mở |
| Kiểm tra mẫu | Chuỗi (`str`) | `Mẫu in hợp lệ.` | Hiển thị vị trí và loại dấu ngoặc bị lỗi hoặc dấu nháy kép chưa đóng |
| Thoát | Lựa chọn (`str`) | `Đã thoát chương trình.` | Lựa chọn không nằm trong khoảng 1-4 |

## 2. Luồng chương trình

1. Chương trình gọi `make_templates()` để tạo danh sách mẫu in ban đầu.
2. Gọi `show_menu()` để hiển thị menu chức năng.
3. Người dùng nhập lựa chọn từ 1 đến 4.
4. Dựa vào lựa chọn:
   - **Chọn 1:** Duyệt danh sách `templates` và hiển thị các mẫu in.
   - **Chọn 2:** Nhập mẫu mới, gọi `add_template()` để làm sạch, kiểm tra và thêm mẫu hợp lệ vào danh sách.
   - **Chọn 3:** Nhập mẫu, gọi `clean()` để kiểm tra dữ liệu, sau đó gọi `check_template()` để kiểm tra ngoặc.
   - **Chọn 4:** Thoát vòng lặp bằng `break`.
5. Nếu dữ liệu không hợp lệ, chương trình bắt `ValueError` và in thông báo lỗi.
6. Nếu chưa chọn thoát, chương trình quay lại menu.

## 3. Chạy tay check_template

**Ví dụ 1: Kiểm tra mẫu `([)]`**

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `([)]` | `(` (1) | `(` | Thêm dấu mở |
| `([)]` | `[` (2) | `(`, `[` | Thêm dấu mở |
| `([)]` | `)` (3) | `(`, `[` | Lỗi: dấu `)` không khớp với `[` ở vị trí 2 |

**Ví dụ 2: Kiểm tra mẫu `{ten_khach}`**

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `{ten_khach}` | `{` (1) | `{` | Thêm dấu mở |
| `{ten_khach}` | `t` đến `h` (2-11) | `{` | Bỏ qua ký tự thường |
| `{ten_khach}` | `}` (12) | `{` | Lấy dấu mở ra khỏi ngăn xếp |
| `{ten_khach}` | Hết chuỗi | Rỗng | Hợp lệ, trả về `None` |

## 4. Big-O, bộ nhớ

Gọi `n` là số ký tự của mẫu in.

| Hàm | Độ phức tạp thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| `push()` | O(1) | O(1) | Thêm một nút vào đầu danh sách liên kết |
| `pop()` | O(1) | O(1) | Lấy nút đầu và cập nhật `head` |
| `peek()` | O(1) | O(1) | Xem phần tử đầu |
| `is_empty()` | O(1) | O(1) | Kiểm tra `head` |
| `size()` | O(1) | O(1) | Trả về biến `_size` |
| `check_template()` | O(n) | O(n) | Duyệt chuỗi một lần, ngăn xếp có thể lưu tối đa n dấu ngoặc mở |
| `is_balanced()` | O(n) | O(n) | Gọi `check_template()` để kiểm tra |
| `clean()` | O(n) | O(n) | Bỏ khoảng trắng hai đầu và kiểm tra độ dài |
| `add_template()` | O(n) | O(n) | Làm sạch và kiểm tra mẫu trước khi thêm |

**Kết luận:**

- Thời gian kiểm tra mẫu in: O(n) vì mỗi ký tự được duyệt tối đa một lần.
- Bộ nhớ phụ trong trường hợp xấu nhất: O(n) khi chuỗi chứa toàn dấu ngoặc mở.
- LinkedStack sử dụng danh sách liên kết đơn, phần tử đầu danh sách (`head`) là đỉnh ngăn xếp.
- Không sử dụng `list` Python để thay thế ngăn xếp.