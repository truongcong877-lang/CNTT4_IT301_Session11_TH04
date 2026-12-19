"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""

from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def xem_lich_su(reader):
    """Menu phụ xem lịch sử quay lại / tiến tới (không làm đổi trạng thái)."""
    while True:
        print("--- XEM LỊCH SỬ ---")
        print("1. Lịch sử quay lại")
        print("2. Lịch sử tiến tới")
        print("0. Quay lại")
        choice = input("Chọn chức năng (0-2): ").strip()

        if choice == "1":
            items = history(reader, "back")
            print(", ".join(items) if items else "(trống)")
        elif choice == "2":
            items = history(reader, "forward")
            print(", ".join(items) if items else "(trống)")
        elif choice == "0":
            return
        else:
            print("Lỗi: Lựa chọn không hợp lệ")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    show_menu()

    while True:
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            code = input("Mã bài: ")
            try:
                current = visit(reader, code)
                print(f"Đang đọc: {current}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "3":
            try:
                current = go_back(reader)
                print(f"Đang đọc: {current}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "4":
            try:
                current = go_forward(reader)
                print(f"Đang đọc: {current}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "5":
            xem_lich_su(reader)
        elif choice == "6":
            print("Tạm biệt!")
            break
        else:
            print("Lỗi: Lựa chọn không hợp lệ")

        if choice != "6":
            print("[menu chính]")


if __name__ == "__main__":
    main()
