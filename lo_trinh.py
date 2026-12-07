"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def check_pos(pos, limit):
    """Kiểm tra vị trí pos nằm trong khoảng 1 đến limit; sai báo ValueError("Vị trí phải từ 1 đến <limit>")."""
    if not isinstance(pos, int) or pos < 1 or pos > limit:
        raise ValueError(f"Vị trí phải từ 1 đến {limit}")


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    check_pos(pos, len(route) + 1)  # kiểm tra vị trí trước, rồi mới kiểm tra tên
    name = check_name(name)
    old_len = len(route)
    index = pos - 1                 # chỉ số tính từ 0 của ô cần chèn
    route.append(name)              # thêm một ô ở cuối (tạm thời chứa tên mới)
    shifted = 0                     # số điểm đã dịch sang phải
    # Dịch từ cuối về đầu: đi xuôi chiều sẽ ghi đè mất điểm dừng
    for i in range(old_len, index, -1):
        route[i] = route[i - 1]
        shifted += 1
    route[index] = name
    return shifted


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    check_pos(pos, len(route))
    index = pos - 1
    removed_name = route[index]
    shifted = 0  # số điểm đã dịch sang trái
    # Dịch từ trước ra sau: các điểm sau vị trí xóa lùi về một ô
    for i in range(index, len(route) - 1):
        route[i] = route[i + 1]
        shifted += 1
    route.pop()  # bỏ ô cuối (đã bị dư sau khi dịch)
    return removed_name, shifted


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    left = i    # chỉ số đầu đoạn
    right = j   # chỉ số cuối đoạn
    swaps = 0   # số lần đổi chỗ
    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    check_pos(k, len(route))
    last = len(route) - 1
    swaps = reverse_range(route, 0, k - 2)       # đảo đoạn đầu: các điểm trước điểm thứ k
    swaps += reverse_range(route, k - 1, last)   # đảo đoạn sau: từ điểm thứ k đến cuối
    swaps += reverse_range(route, 0, last)       # đảo cả lộ trình
    return swaps
