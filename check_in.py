"""Các hàm nghiệp vụ của quầy check-in Vietjet VJ123."""

import re


PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Hoàng Văn Hùng", 25],
    ["QT609", "Quách Thanh Tú", 18],
]


def make_passengers():
    """Trả về bản sao độc lập của danh sách mẫu."""
    return [passenger.copy() for passenger in PASSENGERS]


def normalize_code(code):
    """Chuẩn hóa mã đặt chỗ và kiểm tra đúng định dạng."""
    code = code.strip().upper()
    if re.fullmatch(r"[A-Z]{2}[0-9]{3}", code) is None:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_positive_int(k):
    """Kiểm tra k là số nguyên dương."""
    try:
        if type(k) is not int and not isinstance(k, str):
            raise ValueError
        k = int(k)
        if k <= 0:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("Số hành khách phải là số nguyên dương") from None
    return k


def first_k(passengers, k):
    """Trả về tối đa k hành khách đầu."""
    k = parse_positive_int(k)
    return passengers[:k]


def last_k(passengers, k):
    """Trả về tối đa k hành khách cuối, giữ thứ tự tăng dần."""
    k = parse_positive_int(k)
    return passengers[-k:]


def check_in(passengers, code, full_name, luggage):
    """Chèn khách vào đúng vị trí, trả về vị trí tính từ 1.

    ValueError nếu mã sai định dạng, mã đã check-in, họ tên trống
    hoặc hành lý không phải số nguyên từ 0 đến 40.
    Danh sách không thay đổi nếu có lỗi.
    """
    code = normalize_code(code)
    full_name = full_name.strip()

    # Duyệt đến vị trí đầu tiên có mã lớn hơn hoặc bằng mã mới.
    index = 0
    while index < len(passengers) and passengers[index][0] < code:
        index += 1

    if index < len(passengers) and passengers[index][0] == code:
        raise ValueError("Mã đặt chỗ đã check-in")
    if not full_name:
        raise ValueError("Họ tên không được để trống")

    try:
        if type(luggage) is not int and not isinstance(luggage, str):
            raise ValueError
        luggage = int(luggage)
        if not 0 <= luggage <= 40:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40") from None

    # Chỉ thay đổi danh sách sau khi tất cả dữ liệu hợp lệ.
    passengers.insert(index, [code, full_name, luggage])
    return index + 1


def linear_search(passengers, code):
    """Trả về (hành khách hoặc None, số mã đã xét)."""
    code = normalize_code(code)
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
    return None, comparisons


def early_stop_search(passengers, code):
    """Tìm tuần tự có dừng sớm trên danh sách đã sắp xếp."""
    code = normalize_code(code)
    comparisons = 0
    for passenger in passengers:
        # Mỗi hành khách được xét tính là một lần so sánh mã.
        comparisons += 1
        if passenger[0] == code:
            return passenger, comparisons
        if passenger[0] > code:
            break
    return None, comparisons


def luggage_stats(passengers):
    """Trả về (tổng kg, số khách vượt 20 kg), bộ nhớ phụ O(1)."""
    total_kg = 0
    overweight_count = 0
    for passenger in passengers:
        luggage = passenger[2]
        total_kg += luggage
        if luggage > 20:
            overweight_count += 1
    return total_kg, overweight_count
