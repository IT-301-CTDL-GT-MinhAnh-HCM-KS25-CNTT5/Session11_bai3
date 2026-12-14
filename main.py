
"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                print("\n===== DANH SÁCH MẪU IN =====")
                for i, template in enumerate(templates, start=1):
                    print(f"{i}. {template}")

            elif choice == "2":
                text = input("Nhập mẫu in mới: ")
                result = add_template(templates, text)
                print(f"Đã thêm mẫu: {result}")

            elif choice == "3":
                text = input("Nhập mẫu cần kiểm tra: ")
                text = clean(text)
                error = check_template(text)

                if error is None:
                    print("Mẫu in hợp lệ.")
                else:
                    print(f"Mẫu in không hợp lệ: {error}")

            elif choice == "4":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Vui lòng chọn từ 1 đến 4.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
