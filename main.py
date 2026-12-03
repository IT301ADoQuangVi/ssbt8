"""Chương trình menu dòng lệnh gợi ý combo GrabFood. Chạy: python main.py"""
from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu; dữ liệu sai được báo và chương trình tiếp tục."""
    menu = make_menu()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                for code, name, price in menu:
                    print(f"{code} | {name} | {money(price)}")
            case "2":
                try:
                    budget = parse_budget(input("Ngân sách (đồng): "))
                    combo = best_combo(menu, budget)
                    if not combo:
                        print("Không có món nào vừa ngân sách.")
                    else:
                        total = sum(item[2] for item in combo)
                        names = ", ".join(item[1] for item in combo)
                        print(f"Combo {money(total)} ({len(combo)} món): {names}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                print("1. Giải pháp 1  2. Giải pháp 2")
                solution = input("Chọn giải pháp: ").strip()
                if solution not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue
                try:
                    budget = parse_budget(input("Ngân sách (đồng): "))
                    prices = [item[2] for item in menu]
                    counter = count_combos_v1 if solution == "1" else count_combos_v2
                    total = counter(prices, budget)
                    print(f"Có {total} combo trong {money(budget)}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for size, first, second in benchmark(SIZES):
                    print(f"{size} | {first:.2f} | {second:.2f}")
            case "5":
                print("Chúc ngon miệng!")
                break
            case "":
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            case _:
                if choice.isdigit():
                    print("Lựa chọn không hợp lệ.")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
