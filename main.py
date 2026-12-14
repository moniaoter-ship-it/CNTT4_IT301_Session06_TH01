"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_shelf(shelf):
    print("\nDANH SÁCH THUỐC")

    for drug in shelf.items():
        print(drug[0], "-", drug[1], "-", drug[2], "hộp")

    print("Size:", shelf.size())
    print("Capacity:", shelf.capacity())
    print("Copies:", shelf.copies)


def main():
    shelf = make_shelf()

    while True:
        print("\n===== QUẦY THUỐC LONG CHÂU =====")
        print("1. Xem quầy thuốc")
        print("2. Nhập thuốc")
        print("3. Tra cứu thuốc")
        print("4. Bán thuốc")
        print("5. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            show_shelf(shelf)

        elif choice == "2":
            code = input("Nhập mã thuốc: ")
            name = input("Nhập tên thuốc: ")
            qty = input("Nhập số hộp: ")

            try:
                result, drug = receive(shelf, code, name, qty)

                if result == "cộng":
                    print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
                else:
                    print(f"Đã thêm mới {drug[0]}: còn {drug[2]} hộp.")

            except ValueError as e:
                print(e)

        elif choice == "3":
            code = input("Nhập mã thuốc cần tìm: ")
            index = shelf.find(code.strip())

            if index is None:
                print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
            else:
                drug = shelf.get(index)
                print(
                    f"Vị trí {index}: {drug[1]}, còn {drug[2]} hộp "
                    f"(so sánh {shelf.checks} mã)."
                )

        elif choice == "4":
            code = input("Nhập mã thuốc cần bán: ")
            qty = input("Nhập số hộp cần bán: ")

            try:
                drug = sell(shelf, code, qty)
                print(f"Đã bán thuốc {drug[0]}: còn {drug[2]} hộp.")
            except ValueError as e:
                print(e)

        elif choice == "5":
            print("Đã đóng quầy. Chúc sức khỏe!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()