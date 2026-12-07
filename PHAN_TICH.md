# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sao kê gần nhất | Số giao dịch k >= 1 (chuỗi đổi sang int) | In k giao dịch mới nhất trước dạng <mã> \| <nội dung> \| <+/-tiền> | Bẫy 1 (k > len(txs)): in toàn bộ; (lịch sử rỗng): không in gì; Bẫy 4 (300.000 giao dịch): dưới 1 giây; Bẫy 5 (k <= 0 hoặc không phải số): Lỗi: Số giao dịch phải là số nguyên dương |
| 2. Ghi giao dịch | Nội dung (chuỗi khác rỗng), Số tiền (chuỗi đổi sang int khác 0) | Đã ghi <mã>: <+/-tiền>. (mã tự sinh MB006...) | Bẫy 2 (nội dung trống): Lỗi: Nội dung không được để trống; (số tiền 0, -0, 1.5, chữ, dấu -): Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra) |
| 3. Quan sát dung lượng list | Số phần tử n từ 1 đến 100 (chuỗi đổi sang int) | Bảng số phần tử \| getsizeof (byte) tại các mốc đổi dung lượng | Bẫy 3 (đúng theo máy đang chạy); Bẫy 5 (ngoài 1..100 hoặc không phải số): Lỗi: Số phần tử phải là số nguyên từ 1 đến 100 |
| 4. Đo bản cũ và bản mới | Không cần nhập thêm (chạy với n = 20.000, 40.000, 80.000) | Bảng n \| insert(0) (ms) \| đọc từ cuối (ms) | Không có |
| 5. Thoát và Menu chính | Lựa chọn menu 1-5 (chuỗi) | Chuyển chức năng hoặc chọn 5 in Cảm ơn quý khách đã sử dụng MB Bank! rồi thoát | Bẫy 5 (nhập khác 1..5): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo txs = make_txs() để lấy bản sao 5 giao dịch mẫu từ MB001 đến MB005.
2. Chạy vòng lặp while True:
   - Gọi show_menu() để in menu chính.
   - Đọc lựa chọn choice từ bàn phím:
     - Nếu chọn 1: nhập k, kiểm tra k là số nguyên dương; gọi latest_first(txs, k) và in từng giao dịch.
     - Nếu chọn 2: nhập nội dung và số tiền, gọi add_tx(txs, content, amount_text); nếu gặp ValueError thì in Lỗi: <thông báo> mà không dừng chương trình.
     - Nếu chọn 3: nhập n (1-100), gọi capacity_steps(n) và in bảng các mốc getsizeof.
     - Nếu chọn 4: gọi benchmark((20000, 40000, 80000)) và in bảng so sánh thời gian (ms).
     - Nếu chọn 5: in Cảm ơn quý khách đã sử dụng MB Bank! rồi break thoát vòng lặp.
     - Nếu nhập khác 1 đến 5: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 3. insert(0) và đọc từ cuối

- Số phần tử bị dịch khi statement_slow dựng sao kê n giao dịch: Mỗi lần gọi insert(0, tx) khi list kết quả đang có i phần tử thì toàn bộ i phần tử đó phải dịch sang phải 1 ô. Tổng số lượt dịch cho n giao dịch là 0 + 1 + 2 + ... + (n - 1) = n(n - 1) / 2.
- Big-O hai cách: statement_slow dùng insert(0) có độ phức tạp O(n^2); latest_first đọc từ cuối và append có độ phức tạp O(n) (không phải dịch chuyển phần tử).

Phiên bản Python, máy đo: Python 3.14.6 (64-bit), Windows.

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 | 38.4 | 0.48 |
| 40.000 | 151.6 | 1.30 |
| 80.000 | 608.9 | 3.20 |

Nhận xét khi n gấp đôi:
- Với insert(0): thời gian tăng khoảng 4 lần (x3.9 từ 20k lên 40k, x4.0 từ 40k lên 80k), khớp với độ phức tạp O(n^2).
- Với đọc từ cuối và append: thời gian chỉ tăng khoảng 2.5 - 2.7 lần, giữ ở mức vài mili-giây ngay cả với 80.000 giao dịch.

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| 0 | 56 | (ban đầu) |
| 1 | 88 | +32 byte (đủ chứa 4 con trỏ) |
| 5 | 120 | +32 byte (đủ chứa 8 con trỏ) |
| 9 | 184 | +64 byte (đủ chứa 16 con trỏ) |
| 17 | 248 | +64 byte (đủ chứa 24 con trỏ) |
| 25 | 312 | +64 byte (đủ chứa 32 con trỏ) |
| 33 | 376 | +64 byte (đủ chứa 40 con trỏ) |

Vì sao append tính trung bình vẫn nhanh: Khi list đầy và phải cấp phát vùng nhớ mới, Python không chỉ tăng thêm 1 ô mà cấp phát dư ra nhiều ô trống (tăng theo tỉ lệ hoặc theo từng khối lớn dần: 4, 8, 16, 24, 32, 40...). Nhờ phần dung lượng dự phòng này, rất nhiều lần append tiếp theo chỉ việc ghi thẳng vào ô trống có sẵn với chi phí O(1) mà không cần cấp phát lại hay chép sang vùng nhớ mới, nên chi phí trung bình (amortized) cho mỗi lần append vẫn là O(1).
