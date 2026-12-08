# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách đơn | `orders` (`list[list]`) | Từng dòng `<i>. <mã> \| <trạng thái> \| <tiền>`, cuối cùng `Tổng: <n> đơn` | Rỗng: `Chưa có đơn nào.` |
| 2. Nhận đơn | `code` (`str`), `amount_text` (`str`) | `Đã nhận đơn <mã> (<tiền>).` (thêm `[mã, "MOI", số_tiền]` vào cuối) | Mã sai: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`<br>Tiền sai: `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Hủy đơn | `code` (`str`) | `Đã hủy <k> đơn.` | Không có đơn `"MOI"` khớp mã: `Lỗi: Không có đơn <MÃ> đang chờ` |
| 4.1. Bỏ đơn hủy | Lựa chọn `"1"` (`str`) | `Đã bỏ <k> đơn hủy. Còn <n> đơn.` | Không có đơn hủy / list rỗng: `Đã bỏ 0 đơn hủy. Còn <n> đơn.` |
| 4.2. Gộp đơn trùng liền nhau | Lựa chọn `"2"` (`str`) | `Đã gộp <k> đơn trùng. Còn <n> đơn.` | `A, B, A` / rỗng / 1 đơn: `Đã gộp 0 đơn trùng. Còn <n> đơn.` |
| 4.3. Đảo thứ tự | Lựa chọn `"3"` (`str`) | `Đã đảo thứ tự danh sách.` | Rỗng / 1 đơn: giữ nguyên thứ tự, in `Đã đảo thứ tự danh sách.` |
| Menu chính / Menu phụ | Lựa chọn phím (`str`) | Chạy chức năng tương ứng; phím `"5"` in `Đã chốt danh sách đơn. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `orders = make_orders()` và vào vòng lặp `while True` trong `main()`.
2. Gọi `show_menu()` và đọc lựa chọn từ người dùng.
3. Lựa chọn `"1"`: gọi `show_orders(orders)`.
4. Lựa chọn `"2"`: đọc `code`, `amount_text`, gọi `add_order(orders, code, amount_text)` trong khối `try/except ValueError`.
5. Lựa chọn `"3"`: đọc `code`, gọi `cancel_order(orders, code)` trong khối `try/except ValueError`.
6. Lựa chọn `"4"`: gọi `clean_menu(orders)` để chọn `1` (`drop_cancelled`), `2` (`merge_duplicates`), hoặc `3` (`reverse_in_place`).
7. Lựa chọn `"5"`: in thông báo chốt danh sách và thoát vòng lặp.
8. Lựa chọn khác ở menu chính: in thông báo lỗi lựa chọn và lặp lại.

## 3. Chạy tay compact

Danh sách ban đầu (`SAMPLE`, 9 phần tử):
`[PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)]`.

Gộp nhóm giữ thứ tự: `moi = [PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006]`, `huy = [PC1002, PC1004]`, tạo `merged = moi + huy` và gán tại chỗ vào `orders`:

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 (`PC1001`) | 0 | `['PC1001', 'PC1002', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | 0 |
| 1 (`PC1003`) | 1 | `['PC1001', 'PC1003', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | 1 |
| 2 (`PC1003`) | 2 | `['PC1001', 'PC1003', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | 2 |
| 3 (`PC1005`) | 3 | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | 3 |
| 4 (`PC1005`) | 4 | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | 4 |
| 5 (`PC1005`) | 5 | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1005', 'PC1005', 'PC1005', 'PC1006']` | 5 |
| 6 (`PC1006`) | 6 | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1005', 'PC1006', 'PC1005', 'PC1006']` | 6 |
| 7 (`PC1002`) | 7 | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1005', 'PC1006', 'PC1002', 'PC1006']` | 7 |
| 8 (`PC1004`) | 8 | `['PC1001', 'PC1003', 'PC1003', 'PC1005', 'PC1005', 'PC1005', 'PC1006', 'PC1002', 'PC1004']` | 8 |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| `remove` trong vòng lặp | Tệ nhất $\approx \frac{n^2}{4}$ lần dịch chuyển phần tử | $O(n^2)$ |
| Dồn tại chỗ | Tối đa $n$ lần gán/dịch trong một lượt duyệt | $O(n)$ |

**Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?**
Sau khi vòng lặp dồn các phần tử hợp lệ về đoạn `[0 : k]` trong một lượt $O(n)$, phần đuôi từ `k` trở đi không còn phần tử hợp lệ nào cần xét lại. Lệnh `del orders[k:]` thực hiện **một lần duy nhất** ở cuối với chi phí $O(n - k) = O(n)$, không nhân thêm hệ số theo số lượng phần tử bị loại bỏ nên độ phức tạp tổng thể vẫn là $O(n)$ và xử lý mượt 200.000 đơn trong dưới 2 giây.
```[cite: 2, 5, 6]