# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng         | Dữ liệu nhập (kiểu)     | Kết quả in ra khi hợp lệ                                          | Thông báo trong các bẫy                                                                           |
| ------------------- | --------------------------- | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 1. Xem quầy thuốc | Không cần nhập           | Hiển thị mã thuốc, tên thuốc, số hộp, size, capacity, copies. | Không có thuốc thì danh sách trống.                                                             |
| 2. Nhập thuốc     | Mã thuốc                  | mã cũ : LC102 25 hộp <br />mã mới : LC104 30 hộp               | Mã sai định dạng. Số hộp phải là số nguyên dương. Tên thuốc không được để trống. |
| 3. Tra cứu thuốc  | Mã thuốc (str)            | Vị trí 0: Panadol Extra, còn 24 hộp (so sánh 1 mã).             | Không tìm thấy thuốc (so sánh 3 mã).                                                            |
| 4. Bán thuốc      | Mã thuốc                  | Đã bán LC101, còn 20 hộp.                                        | Không có LC999. Số hộp phải là số nguyên dương. Không đủ hàng, còn 24 hộp.            |
| 5. Thoát           | Lựa chọn 5 (str)          | Đã đóng quầy                                                     | Không có.                                                                                           |
| Menu sai            | Lựa chọn ngoài 1-5 (str) | Không có.                                                           | Vui lòng nhập số từ 1 đến 5.                                                                    |

## 2. Luồng chương trình

1. Khởi tạo quầy thuốc bằng hàm make_shelf(), tạo sẵn 3 thuốc.
2. Hiển thị menu gồm 5 chức năng.
3. Nhập lựa chọn từ bàn phím.
4. Nếu chọn 1: Gọi items() để lấy danh sách thuốc và hiển thị thông tin quầy.
5. Nếu chọn 2: Nhập mã, tên và số hộp, gọi receive().
   - Kiểm tra mã thuốc.
   - Kiểm tra số hộp là số nguyên dương.
   - Nếu mã đã tồn tại thì cộng thêm số hộp.
   - Nếu mã chưa tồn tại thì kiểm tra tên và thêm thuốc mới.
6. Nếu chọn 3: Nhập mã thuốc, gọi find() để tìm vị trí và đếm số lần so sánh.
7. Nếu chọn 4: Nhập mã và số hộp cần bán, gọi sell(). Kiểm tra số lượng tồn trước khi trừ.
8. Nếu chọn 5: In thông báo và kết thúc chương trình.
9. Nếu nhập sai lựa chọn: In thông báo lỗi và quay lại menu.

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
| ---------- | ---- | -------- | ------ |
| 1          | 1    | 1        | 0      |
| 2          | 2    | 2        | 1      |
| 3          | 3    | 4        | 3      |
| 4          | 4    | 4        | 3      |
| 5          | 5    | 8        | 7      |
| 6          | 6    | 8        | 7      |
| 7          | 7    | 8        | 7      |
| 8          | 8    | 8        | 7      |
| 9          | 9    | 16       | 15     |

Khi mảng đầy, capacity tăng gấp đôi và chép dữ liệu cũ sang mảng mới.

Sau 9 lần thêm: 1 + 2 + 4 + 8 = 15 lần chép.

Với n lần thêm, tổng số lần chép nhỏ hơn 2n, nên có độ phức tạp O(n). Trung bình mỗi lần thêm là O(1).

## 4. Tìm theo mã và Big-O

| Thao tác                            | Big-O | Lý do                                                                |
| ------------------------------------ | ----- | --------------------------------------------------------------------- |
| `append()` không đổi vùng nhớ | O(1)  | Chỉ cần gán thuốc vào ô trống cuối mảng.                     |
| `append()` có đổi vùng nhớ    | O(n)  | Phải tạo mảng mới và chép toàn bộ phần tử cũ.              |
| `append()` trung bình             | O(1)  | Chỉ thỉnh thoảng mới phải tăng capacity và chép dữ liệu.    |
| `find()`                           | O(n)  | Phải duyệt danh sách để tìm mã thuốc.                         |
| `items()`                          | O(n)  | Duyệt các phần tử đang sử dụng để tạo danh sách kết quả. |

find(): Đầu danh sách 1 lần, cuối danh sách 3 lần, không tìm thấy 3 lần so sánh.

Kết luận: Hiểu cách hoạt động của mảng động, tăng capacity, tìm kiếm và quản lý thuốc trong quầy.
