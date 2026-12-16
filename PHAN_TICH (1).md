# Phân tích và thiết kế: kiểm tra thẻ định dạng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `find_tags(text)` | `text`: chuỗi `str` | Danh sách các bộ `(vị trí, thẻ)` | Không nhận diện dấu `<` không tạo thành thẻ hợp lệ |
| `check_tags(text)` | `text`: chuỗi `str` | `None` | Trả về chuỗi thông báo lỗi đầu tiên: không khớp, không có thẻ mở hoặc chưa đóng |
| `review_message(text)` | `text`: chuỗi `str` | Chuỗi `Hợp lệ (n thẻ).` | Chuỗi `Từ chối: <dòng lỗi>` |

**Nguyên tắc xử lý:**
- Thẻ mở: đưa vào Stack.
- Thẻ đóng: kiểm tra với thẻ mở ở đỉnh Stack.
- Thẻ tự đóng: bỏ qua, không đưa vào Stack.
- Tên thẻ được chuyển về chữ thường trước khi so sánh.
- Nếu hết mô tả mà Stack vẫn còn phần tử, báo thẻ mở nằm trên đỉnh Stack.

## 2. Ngăn xếp lưu gì; chạy tay

Mỗi phần tử trong Stack lưu:
- Tên thẻ đã chuyển về chữ thường.
- Vị trí xuất hiện của thẻ mở.
- Chuỗi thẻ mở đã chuẩn hóa.

Ví dụ phần tử: `("i", 8, "<i>")`.

Chạy tay với mô tả: `<b>Giảm <i>50%</b></i>`

| Thẻ (vị trí) | Thao tác | Ngăn xếp sau thẻ |
|---|---|---|
| `<b>` (0) | Đẩy `<b>` vào Stack | `[("<b>", 0)]` |
| `<i>` (8) | Đẩy `<i>` vào Stack | `[("<b>", 0), ("<i>", 8)]` |
| `</b>` (14) | So sánh với `<i>` trên đỉnh, không khớp | Báo lỗi ngay |

Thông báo:
`Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8`

Không xử lý tiếp `</i>` vì đã tìm thấy lỗi đầu tiên.

## 3. Ba kiểu sai và ba thông báo

| Kiểu sai | Điều kiện phát hiện | Thông báo |
|---|---|---|
| Không khớp thứ tự lồng | Thẻ đóng khác tên thẻ ở đỉnh Stack | `Thẻ </b> ở vị trí 14 không khớp với <i> ở vị trí 8` |
| Thẻ đóng không có thẻ mở | Gặp thẻ đóng khi Stack rỗng | `Thẻ </u> ở vị trí 12 không có thẻ mở` |
| Thẻ mở chưa đóng | Kết thúc mô tả mà Stack chưa rỗng | `Thẻ <i> ở vị trí 8 chưa đóng` |

## 4. Thẻ chưa đóng: báo thẻ nào?

Khi kết thúc mô tả, nếu Stack còn nhiều thẻ chưa đóng thì báo thẻ ở đỉnh Stack.

Lý do: Stack hoạt động theo LIFO (vào sau ra trước). Thẻ mở sau cùng phải được đóng trước. Nếu nó chưa được đóng thì đây là thẻ gần nhất gây ra tình trạng lồng chưa hoàn chỉnh.

Ví dụ: `<b>Hàng <i>mới`

Stack còn `<b>` và `<i>`. Báo `<i>` vì đây là thẻ mở sau cùng.

## 5. Vì sao chỉ đếm số thẻ mở và đóng là sai?

Ví dụ: `<b><i></b></i>`

Số thẻ mở và đóng của từng tên đều bằng nhau:
- `<b>` có một thẻ mở và một thẻ đóng.
- `<i>` có một thẻ mở và một thẻ đóng.

Tuy nhiên, thứ tự lồng sai vì `</b>` xuất hiện khi `<i>` vẫn đang nằm trên đỉnh Stack.

Vì vậy, phải dùng Stack để kiểm tra đúng thứ tự, không thể chỉ đếm số lượng.

## 6. Nếu cho phép thuộc tính trong thẻ

Ví dụ: `<a href=...>`

**Phần cần thay đổi:**
- Hàm `find_tags` phải phân tích được tên thẻ và thuộc tính.
- Cần tách tên thẻ khỏi phần thuộc tính để lấy tên chính xác khi so sánh.

**Phần giữ nguyên:**
- Cơ chế Stack.
- Cách lưu vị trí thẻ mở.
- Cách xử lý thẻ mở, thẻ đóng và thẻ tự đóng.
- Quy tắc LIFO và cách phát hiện ba kiểu lỗi.

## 7. Bộ dữ liệu thử

| Mô tả | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `<b>Tai nghe</b> <i>chống ồn</i><br/>Pin <b>30 giờ</b>` | Hợp lệ (7 thẻ) | Hợp lệ (7 thẻ). |
| `<b>Giảm <i>50%</b></i>` | Từ chối: Thẻ `</b>` ở vị trí 14 không khớp với `<i>` ở vị trí 8 | Từ chối: Thẻ `</b>` ở vị trí 14 không khớp với `<i>` ở vị trí 8  |
| `Giá < 100k, </u>bảo hành 12 tháng` | Từ chối: Thẻ `</u>` ở vị trí 12 không có thẻ mở | Từ chối: Thẻ `</u>` ở vị trí 12 không có thẻ mở |
| `<B>Hàng chính hãng</b>` | Hợp lệ (2 thẻ). | Hợp lệ (2 thẻ) |
| `<ul><li>Màu đen<li>Màu trắng</ul>` | Từ chối: Thẻ `</ul>` ở vị trí 28 không khớp với `<li>` ở vị trí 15 | Từ chối: Thẻ `</ul>` ở vị trí 28 không khớp với `<li>` ở vị trí 15 |
| `Không có thẻ nào` | Hợp lệ (0 thẻ) | Hợp lệ (0 thẻ) |
| `<b>Hàng <i>mới` | Từ chối: Thẻ `<i>` ở vị trí 8 chưa đóng | Từ chối: Thẻ `<i>` ở vị trí 8 chưa đóng |
| `<b><i>x</i></b>` | Hợp lệ (4 thẻ) | Hợp lệ (4 thẻ) |

## 8. Độ phức tạp

Gọi:
- `n`: độ dài mô tả.
- `t`: số lượng thẻ được `find_tags` nhận diện.

| Thao tác | Độ phức tạp |
|---|---|
| Tìm và tách thẻ bằng `find_tags` | O(n) |
| Duyệt danh sách thẻ và xử lý Stack | O(t) |
| Tổng thời gian | O(n + t), tương đương O(n) |
| Bộ nhớ phụ | O(t) |

Stack có thể chứa tối đa `t` thẻ mở. Việc thêm và lấy phần tử ở cuối list đều có độ phức tạp O(1) trung bình.
Giải pháp dùng vòng lặp, không dùng đệ quy nên xử lý được 20.000 thẻ lồng nhau mà không phụ thuộc giới hạn độ sâu đệ quy của Python.