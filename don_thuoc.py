"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""
import re

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]

_CODE_RE = re.compile(r"^PC\d{4}$")


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    clean_code = (code or "").strip().upper()
    if not _CODE_RE.fullmatch(clean_code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    raw_amount = (amount_text or "").strip()
    if not raw_amount.isdigit():
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(raw_amount)
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    item = [clean_code, "MOI", amount]
    orders.append(item)
    return item


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    target_code = (code or "").strip().upper()
    count = 0

    for order in orders:
        if order[0] == target_code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {target_code} đang chờ")

    return count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    moi_list = []
    huy_list = []

    for order in orders:
        if order[1] == "MOI":
            moi_list.append(order)
        else:
            huy_list.append(order)

    merged = moi_list + huy_list
    assign_count = 0

    for idx, order in enumerate(merged):
        if orders[idx] is not order:
            orders[idx] = order
            assign_count += 1

    return len(moi_list), assign_count


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    write_pos = 0
    n = len(orders)

    for read_pos in range(n):
        if orders[read_pos][1] != "HUY":
            if write_pos != read_pos:
                orders[write_pos] = orders[read_pos]
            write_pos += 1

    removed = n - write_pos
    if removed > 0:
        del orders[write_pos:]
    return removed


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    if not orders:
        return 0

    write_pos = 1
    n = len(orders)

    for read_pos in range(1, n):
        if orders[read_pos][0] != orders[write_pos - 1][0]:
            if write_pos != read_pos:
                orders[write_pos] = orders[read_pos]
            write_pos += 1

    removed = n - write_pos
    if removed > 0:
        del orders[write_pos:]
    return removed


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1