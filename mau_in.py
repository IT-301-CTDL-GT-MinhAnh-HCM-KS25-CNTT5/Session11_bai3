
"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo.

Mẫu in chứa biến trong ngoặc như {ten_khach}, [ma_don], (tong_tien). Các cặp ngoặc (), [], {} phải mở, đóng đúng cặp,
đúng thứ tự. Phần nằm giữa hai dấu nháy kép "..." là văn bản in nguyên, ngoặc trong đó không tính.
Kiểm tra dùng LinkedStack (danh sách liên kết, đỉnh ở head); không dùng list Python làm ngăn xếp.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    """Ngăn xếp cài bằng danh sách liên kết: đỉnh là head."""

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        """Đặt value lên đỉnh."""
        node = Node(value)
        node.next = self.head
        self.head = node
        self._size += 1

    def pop(self):
        """Lấy và trả về phần tử ở đỉnh; rỗng báo IndexError."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        """Phần tử ở đỉnh, không lấy ra."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def is_empty(self):
        """True nếu rỗng."""
        return self.head is None

    def size(self):
        """Số phần tử, không duyệt."""
        return self._size


def check_template(text):
    """Kiểm tra tính hợp lệ của mẫu in."""
    stack = LinkedStack()
    in_quote = False
    quote_pos = 0

    for i, c in enumerate(text):
        pos = i + 1

        if c == '"':
            if not in_quote:
                in_quote = True
                quote_pos = pos
            else:
                in_quote = False
            continue

        if in_quote:
            continue

        if c in "([{":
            stack.push((c, pos))

        elif c in ")]}":
            if stack.is_empty():
                return f"Vị trí {pos}: dấu '{c}' không có dấu mở"

            open_char, open_pos = stack.peek()

            if open_char != PAIRS[c]:
                return f"Vị trí {pos}: dấu '{c}' không khớp với '{open_char}' ở vị trí {open_pos}"

            stack.pop()

    if in_quote:
        return f"Vị trí {quote_pos}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        open_char, open_pos = stack.peek()
        return f"Vị trí {open_pos}: dấu '{open_char}' chưa được đóng"

    return None


def is_balanced(text):
    """True nếu mẫu in hợp lệ."""
    return check_template(text) is None


def clean(text):
    """Bỏ khoảng trắng hai đầu; kiểm tra độ dài."""
    text = text.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")
    return text


def add_template(templates, text):
    """Thêm mẫu hợp lệ vào danh sách."""
    text = clean(text)
    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    """Các mẫu đang dùng."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]
