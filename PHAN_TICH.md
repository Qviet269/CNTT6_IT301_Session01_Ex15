# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `(["KH01", "KH02", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 2 | `(["kh01", " KH01 ", "KH01"], 2)` | `["KH01"]` | `[]` | Sai | `["KH01"]` / `["KH01"]` |
| 3 | `(["KH09", "KH02", "KH09", "KH02"], 2)` | `["KH02", "KH09"]` | `[]` | Sai | `["KH02", "KH09"]` / `["KH02", "KH09"]` |
| 4 | `(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)` | `["KH01", "KH03"]` | `[]` | Sai | `["KH01", "KH03"]` / `["KH01", "KH03"]` |
| 5 | `(["kh02", "KH01"], 1)` | `["KH01", "KH02"]` | `[]` | Sai | `["KH01", "KH02"]` / `["KH01", "KH02"]` |
| 6 | `(["KH01", "KH02", "KH01"], 3)` | `[]` | `[]` | Đúng | `[]` / `[]` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | `(["KH01", "KH01"], 2)` | `if buyers.count(b) > min_orders and b not in result:` | Đề bài yêu cầu lấy khách có từ `min_orders` đơn trở lên (`>=`), nhưng code AI viết dấu `>` nên những khách có đúng `min_orders` đơn bị bỏ qua. |
| 2 | `(["kh01", " KH01 "], 2)` | `for b in buyers:` và `buyers.count(b)` | Không xử lý chữ thường và khoảng trắng thừa trước khi đếm, nên `"kh01"` và `" KH01 "` bị đếm tách riêng thành 2 khách khác nhau. |
| 3 | `(["KH09", "KH02"], 1)` | `result.append(b)` và `return result` | Không sắp xếp `result` tăng dần trước khi trả về, nên mã nào xuất hiện trước trong `buyers` thì đứng trước. |

### Chạy tay lỗi 1
Dữ liệu: `buyers = ["KH01", "KH01"]`, `min_orders = 2` (kết quả đúng: `["KH01"]`).

| Lượt | `b` | `buyers.count(b)` | `buyers.count(b) > 2` | `result` |
|---|---|---|---|---|
| 1 | `"KH01"` | 2 | `2 > 2` -> `False` | `[]` |
| 2 | `"KH01"` | 2 | `2 > 2` -> `False` | `[]` |

Hết vòng lặp hàm trả về `[]`, thiếu `"KH01"`.

### Chạy tay lỗi 2
Dữ liệu: `buyers = ["kh01", " KH01 "]`, `min_orders = 2` (kết quả đúng: `["KH01"]`).

| Lượt | `b` | `buyers.count(b)` | `buyers.count(b) >= 2` (nếu đã sửa lỗi 1) | `result` |
|---|---|---|---|---|
| 1 | `"kh01"` | 1 | `1 >= 2` -> `False` | `[]` |
| 2 | `" KH01 "` | 1 | `1 >= 2` -> `False` | `[]` |

Hết vòng lặp hàm trả về `[]` vì không đưa hai chuỗi về cùng dạng `"KH01"`.

### Chạy tay lỗi 3
Dữ liệu: `buyers = ["KH09", "KH02"]`, `min_orders = 1` (kết quả đúng: `["KH02", "KH09"]`).

| Lượt | `b` | `buyers.count(b)` | `>= 1` và `b not in result` | `result` |
|---|---|---|---|---|
| 1 | `"KH09"` | 1 | `True` -> thêm `"KH09"` | `["KH09"]` |
| 2 | `"KH02"` | 1 | `True` -> thêm `"KH02"` | `["KH09", "KH02"]` |

Hết vòng lặp hàm trả về `["KH09", "KH02"]`, bị ngược thứ tự mã khách.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của `count()` với n đơn của n khách khác nhau: Vòng lặp `for` chạy $n$ lần. Mỗi lần gọi `buyers.count(b)`, Python phải duyệt từ đầu đến cuối list `buyers` ($n$ phần tử) để đếm xem `b` xuất hiện bao nhiêu lần. Vì vậy tổng số lần so sánh là $n \times n = n^2$.

Số lần so sánh của `in result`: Khi `min_orders >= 1` và mỗi khách chỉ có 1 đơn, điều kiện `buyers.count(b) > min_orders` luôn sai nên Python không chạy tiếp phần `b not in result` (tốn 0 lần so sánh). Nếu `min_orders == 0` thì điều kiện đầu luôn đúng; ở lượt thứ $i$ ($i$ từ $0$ đến $n - 1$), `result` đang có $i$ phần tử nên `b not in result` phải kiểm tra lần lượt cả $i$ phần tử đó, tổng cộng là $0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$ lần so sánh.

Big-O thời gian: O(n²) ; bộ nhớ phụ: O(n) (trường hợp tất cả $n$ khách đều đủ điều kiện thì list `result` phải lưu cả $n$ phần tử, không phải O(1)).

Thời gian đo với 50.000 đơn: `[điền số giây sau khi chạy]` giây (Python `[phiên bản]`, máy `[tên máy]`)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Tạo một list mới chứa các mã đã `strip().upper()` rồi mới duyệt, tránh làm thay đổi list `buyers` đầu vào. |
| `buyers.count(b) > min_orders` | Sửa | Đổi thành `>=` để không bỏ sót khách có số đơn bằng đúng `min_orders`, đồng thời đếm trên list đã chuẩn hóa. |
| `b not in result` và `append` | Giữ | Dùng để kiểm tra tránh thêm trùng mã khách vào `result` trong hàm 1. |
| Giá trị trả về `result` | Sửa | Thêm `result.sort()` trước khi `return` để danh sách kết quả xếp tăng dần. |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai vì gọi `count()` bên trong vòng lặp `for` tạo thành vòng lặp lồng nhau O(n²), và `result` tốn tới O(n) bộ nhớ. |

## 5. Giải pháp thứ hai

Ý tưởng: Không dùng `set`, `dict` hay `collections`. Ta tạo một list mới để lưu các mã khách đã chuẩn hóa (`strip().upper()`), sau đó dùng `.sort()` để sắp xếp list này tăng dần. Khi đã sắp xếp, các đơn của cùng một khách sẽ đứng liền nhau. Ta chỉ cần duyệt list này 1 lần từ đầu đến cuối để đếm số đơn liên tiếp của từng khách; khách nào có số đơn `>= min_orders` thì thêm vào `result`. Vì list đã sắp xếp sẵn nên `result` tự động tăng dần và không bị trùng.

Mã giả:

```text
hàm loyal_customers_fast(buyers, min_orders):
    nếu len(buyers) == 0:
        trả về []

    tạo list normalized gồm các mã đã strip().upper() từ buyers
    sắp xếp normalized tăng dần

    result = []
    current = normalized[0]
    count = 1

    for i từ 1 đến len(normalized) - 1:
        if normalized[i] == current:
            count = count + 1
        else:
            if count >= min_orders:
                thêm current vào result
            current = normalized[i]
            count = 1

    if count >= min_orders:
        thêm current vào result

    trả về result