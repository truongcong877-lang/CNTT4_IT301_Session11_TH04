# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy    |
| --------- | ------------------- | ------------------------ | -------------------------- |
| 1         | không               | đang đọc mã ...          | không                      |
| 2         | str                 | đang đọc mã ...          | mã sai định dạng, mã trùng |
| 3         | không               | đang đọc mã trước        | không còn trang để lùi     |
| 4         | không               | đang đọc mã sau          | không còn mã để tiến       |
| 5         | str                 | 1: tiến 2: lùi 0: thoát  | lựa chọn không hợp lệ      |
| 6         | không               | kết thúc chương trình    | không                      |

## 2. Luồng chương trình

chức năng 1: In `Đang đọc: {reader.current}`.
chức năng 2: Nhập mã bài -> gọi `reader.open_article(code)`. Nếu lỗi thì in thông báo lỗi, nếu thành công thì in `Đang đọc: {reader.current}` và xóa `forward`.
chức năng 3: Gọi `reader.go_back()`. Nếu rỗng thì in `Lỗi: Không có bài để quay lại`, ngược lại in `Đang đọc: {reader.current}`.
chức năng 4: Gọi `reader.go_forward()`. Nếu rỗng thì in `Lỗi: Không có bài để tiến tới`, ngược lại in `Đang đọc: {reader.current}`.
chức năng 5: Vào menu phụ xem `back` (gần nhất -> cũ hơn) hoặc `forward` (đỉnh stack -> đáy stack, tức bài sẽ tới trước đứng trước); nếu rỗng in `(trống)`. Không sửa `back`/`forward`.
chức năng 6: In `Tạm biệt!` và thoát vòng lặp.

## 3. Trạng thái sau từng thao tác

| Thao tác             | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
| -------------------- | ------- | ---------------- | --------------------- |
| Khởi tạo             | A100    | []               | []                    |
| 3. Quay lại (lỗi)    | A100    | []               | []                    |
| 2. Mở `a201`         | A201    | ['A100']         | []                    |
| 2. Mở `A202`         | A202    | ['A100', 'A201'] | []                    |
| 2. Mở `A202` (trùng) | A20`    | ['A100', 'A201'] | []                    |

## 4. deque(maxlen) và Big-O

Xóa đầu list (pop(0)): O(n) do phải dời phần tử, dễ lệch chỉ số/xóa nhầm khi cắt thủ công
Hàng đợi đầy: tự loại phần tử cũ nhất ở đầu trái, giữ bài mới nhất ở cuối phải
Big-O: open_article O(1) amortized (xóa forward O(k)); go_back / go_forward O(1); xem lịch sử O(n)
