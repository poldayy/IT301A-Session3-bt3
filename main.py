"""Giao diện dòng lệnh của hệ thống Vietjet Check-in CLI."""

from check_in import (
    make_passengers,
    first_k,
    last_k,
    check_in,
    normalize_code,
    linear_search,
    early_stop_search,
    luggage_stats,
)


def show_menu():
    print("\n===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def format_passenger(passenger):
    code, full_name, luggage = passenger
    return f"{code} | {full_name} | {luggage} kg"


def print_passengers(passengers, start=1):
    for index, passenger in enumerate(passengers, start=start):
        print(f"{index}. {format_passenger(passenger)}")


def view_passengers(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()
    match choice:
        case "1":
            print_passengers(passengers)
            print(f"Tổng: {len(passengers)} hành khách")
        case "2":
            k = input("Số hành khách: ")
            print_passengers(first_k(passengers, k))
        case "3":
            k = input("Số hành khách: ")
            selected = last_k(passengers, k)
            print_passengers(selected, len(passengers) - len(selected) + 1)
        case _:
            print("Lựa chọn không hợp lệ.")


def add_passenger(passengers):
    code = input("Mã đặt chỗ: ")
    full_name = input("Họ tên: ")
    luggage = input("Hành lý ký gửi (kg): ")
    position = check_in(passengers, code, full_name, luggage)
    print(f"Đã check-in {normalize_code(code)} ở vị trí {position}/{len(passengers)}.")


def search_passenger(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = normalize_code(input("Mã đặt chỗ: "))
    if choice == "1":
        label = "Tìm tuần tự"
        passenger, comparisons = linear_search(passengers, code)
    else:
        label = "Tìm có dừng sớm"
        passenger, comparisons = early_stop_search(passengers, code)

    result = f"không có {code}" if passenger is None else format_passenger(passenger)
    print(f"{label}: {result} (so sánh {comparisons} mã).")


def main():
    passengers = make_passengers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            match choice:
                case "1":
                    view_passengers(passengers)
                case "2":
                    add_passenger(passengers)
                case "3":
                    search_passenger(passengers)
                case "4":
                    total_kg, overweight_count = luggage_stats(passengers)
                    print(f"Tổng hành lý: {total_kg} kg")
                    print(f"Số hành khách vượt 20 kg: {overweight_count}")
                case "5":
                    print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nĐóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break


if __name__ == "__main__":
    main()
