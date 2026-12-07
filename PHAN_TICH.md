# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

Lộ trình là list tên điểm dừng. Vị trí tài xế nhập tính từ 1; trong code đổi sang chỉ số `pos - 1`. Hàm nghiệp vụ trong `lo_trinh.py` không gọi `input()`, `print()`; lỗi dữ liệu báo bằng `ValueError`, `main.py` bắt và in `Lỗi: <thông báo>`.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | lựa chọn (str) | chạy chức năng 1-5 | Sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem lộ trình | không | `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | Lộ trình rỗng: in `Lộ trình trống.` (không báo lỗi) |
| 2. Chèn điểm dừng | vị trí (int), tên (str) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` Chèn cuối: dịch 0; chèn đầu: dịch n (bẫy 1); tên được bỏ khoảng trắng hai đầu | Vị trí ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n + 1>`. Vị trí không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`. Tên trống hoặc quá 40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự`. Vị trí kiểm tra trước, tên sau; lỗi thì lộ trình không đổi |
| 3. Xóa điểm dừng | vị trí (int) | `Đã xóa <tên> (dịch <k> điểm).` Xóa cuối: dịch 0 (bẫy 1) | Ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n>`; lộ trình rỗng: `Lỗi: Vị trí phải từ 1 đến 0`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| 4. Sắp lại lộ trình | lựa chọn menu phụ (str) | xem hai dòng dưới | Sai: `Lựa chọn không hợp lệ.` |
| 4.1 Đảo ngược | không | `Đã đảo ngược (<s> lần đổi chỗ).` s = n // 2 | Rỗng hoặc một điểm: 0 lần đổi chỗ, không lỗi |
| 4.2 Bắt đầu từ điểm thứ k | k (int) | `Đã xoay (<s> lần đổi chỗ).` k = 1: giữ nguyên danh sách; k = n: điểm cuối lên đầu (bẫy 3) | k ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n>`; không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| 5. Thoát | không | `Chúc tài xế giao hàng thuận lợi!` | Hết dữ liệu nhập (EOF): thoát êm |

Hàm nghiệp vụ: `insert_stop` trả số điểm dịch; `remove_stop` trả `(tên, số điểm dịch)`; `reverse_range`, `reverse_route`, `rotate_route` trả số lần đổi chỗ.

## 2. Luồng chương trình

```
main:
    route = make_route()
    lặp mãi:
        in menu chính; đọc lựa chọn
        thử:
            1 -> in lộ trình
            2 -> pos = read_pos; đọc tên; insert_stop; in "Đã chèn vào vị trí ..."
            3 -> pos = read_pos; remove_stop; in "Đã xóa ..."
            4 -> menu phụ: 1 reverse_route | 2 k = read_pos; rotate_route
            5 -> in lời chào; thoát
            khác -> in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        bắt ValueError -> in "Lỗi: <thông báo>"   (quay lại menu, không dừng)

insert_stop(route, pos, name):          # n = len(route)
    kiểm tra pos trong 1..n+1; kiểm tra tên
    route.append(name)                  # thêm một ô ở cuối
    với i từ n xuống pos: route[i] = route[i-1]     # dịch từ cuối về, tránh ghi đè
    route[pos-1] = name; trả về n - (pos-1)

remove_stop(route, pos):
    kiểm tra pos trong 1..n; lưu tên route[pos-1]
    với i từ pos-1 đến n-2: route[i] = route[i+1]   # dịch từ trước ra sau
    route.pop() (bỏ ô cuối); trả về (tên, n - pos)

reverse_range(route, i, j):
    trong khi i < j: đổi chỗ route[i], route[j]; i += 1; j -= 1

rotate_route(route, k):
    kiểm tra k trong 1..n
    reverse_range(0, k-2); reverse_range(k-1, n-1); reverse_range(0, n-1)
```

## 3. Số điểm phải dịch

Lộ trình có n điểm, vị trí tính từ 1.

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n | n − pos + 1 (khoảng n/2 khi pos ở giữa) | 0 | Tệ nhất và trung bình O(n); chèn cuối O(1) |
| Xóa | n − 1 | n − pos (khoảng n/2) | 0 | Tệ nhất và trung bình O(n); xóa cuối O(1) |

Ví dụ n = 5: chèn vào vị trí 2 dịch 4 điểm; chèn vào vị trí 6 (cuối) dịch 0; xóa vị trí 3 dịch 2; xóa vị trí 5 (cuối) dịch 0. Chiều dịch: chèn phải dịch từ cuối về, xóa phải dịch từ trước ra sau; đi sai chiều thì mỗi ô bị ghi đè trước khi kịp chép, mất điểm dừng.

## 4. Xoay bằng ba lần đảo

Bắt đầu từ điểm thứ k = 3 trên 5 điểm mẫu: `[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`. Đoạn đầu là hai điểm trước điểm thứ 3 (chỉ số 0..1), đoạn sau là chỉ số 2..4.

| Bước | Lộ trình sau bước | Số lần đổi chỗ |
|---|---|---|
| Đảo đoạn đầu | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền | 1 |
| Đảo đoạn sau | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà | 1 |
| Đảo cả list | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành | 2 |

Kết quả đúng: bắt đầu từ Nhà thờ Đức Bà, hai điểm đầu xuống cuối giữ thứ tự. Tổng 4 lần đổi chỗ.

Vì sao ba lần đảo cho đúng: gọi đoạn đầu là A, đoạn sau là B, lộ trình ban đầu là AB. Đảo từng đoạn cho A' B' (A' là A đảo ngược). Đảo ngược cả list đảo thứ tự các đoạn và đảo luôn nội dung mỗi đoạn: (A' B')' = (B')' (A')' = B A. Hai lần đảo nội dung triệt tiêu nhau, còn lại B đứng trước A, đúng thứ tự bên trong mỗi đoạn.

Số lần đổi chỗ: đảo một đoạn dài m cần m // 2 lần. Tổng = (k − 1) // 2 + (n − k + 1) // 2 + n // 2, xấp xỉ n/2 + n/2 = n, nên O(n). Với n = 200.000, k = 100.001: 50.000 + 50.000 + 100.000 = 200.000 lần.

Bộ nhớ phụ: chỉ vài biến (left, right, swaps), O(1). Cách cắt lát `route[k-1:] + route[:k-1]` tạo list mới dài n, O(n) bộ nhớ phụ, với lộ trình hàng trăm nghìn điểm là thêm một bản sao cả lộ trình.
