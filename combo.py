"""Các hàm nghiệp vụ cho GrabFood Combo Advisor CLI."""
import timeit

SAMPLE_MENU = [
    ["CT01", "Cơm tấm sườn", 55000], ["CT02", "Cơm tấm sườn bì chả", 69000], ["CT03", "Canh khổ qua", 25000],
    ["CT04", "Trà đá", 5000], ["CT05", "Chả trứng thêm", 15000], ["CT06", "Nước sâm", 18000], ["CT07", "Sườn thêm", 30000],
]


def make_menu():
    """Có sẵn. Trả về bản sao thực đơn mẫu."""
    return [m[:] for m in SAMPLE_MENU]


def make_big_prices(n):
    """Có sẵn. Giá n món giả lập (đồng)."""
    return [5000 + (k * 7919) % 60 * 1000 for k in range(n)]


def money(amount):
    """Có sẵn. 99000 -> "99.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_budget(text):
    """Có sẵn. Ngân sách là số nguyên từ 10.000 đến 2.000.000; sai báo ValueError."""
    text = text.strip()
    if not text.isdigit() or not 10000 <= int(text) <= 2000000:
        raise ValueError("Ngân sách phải là số nguyên từ 10.000 đến 2.000.000")
    return int(text)


def count_combos_v1(prices, budget):
    """Vét cạn cây nhị phân lấy hoặc bỏ từng món."""
    def search(index, total):
        if index == len(prices):
            return int(0 < total <= budget)
        return search(index + 1, total) + search(index + 1, total + prices[index])

    return search(0, 0)


def count_combos_v2(prices, budget):
    """Quay lui theo giá tăng dần, cắt nhánh không thể vừa ngân sách."""
    sorted_prices = sorted(prices)

    def search(start, remaining):
        count = 0
        for index in range(start, len(sorted_prices)):
            price = sorted_prices[index]
            if price > remaining:
                break
            count += 1
            count += search(index + 1, remaining - price)
        return count

    return search(0, budget)


def best_combo(menu, budget):
    """Tìm tổng lớn nhất; hòa thì ít món hơn, sau đó ưu tiên món đứng trước."""
    best_indices = []
    best_total = 0
    best_count = 0
    chosen = []

    def search(index, total):
        nonlocal best_indices, best_total, best_count
        if index == len(menu):
            if chosen and (
                total > best_total
                or (total == best_total and (
                    len(chosen) < best_count
                    or (len(chosen) == best_count and tuple(chosen) < tuple(best_indices))
                ))
            ):
                best_indices = chosen[:]
                best_total = total
                best_count = len(chosen)
            return

        search(index + 1, total)
        price = menu[index][2]
        if total + price <= budget:
            chosen.append(index)
            search(index + 1, total + price)
            chosen.pop()

    search(0, 0)
    return [menu[index] for index in best_indices]


def benchmark(sizes, budget=150000, number=1):
    """Đo thời gian hai giải pháp bằng timeit, trả về mili giây."""
    rows = []
    for size in sizes:
        prices = make_big_prices(size)
        first = timeit.timeit(lambda: count_combos_v1(prices, budget), number=number) * 1000
        second = timeit.timeit(lambda: count_combos_v2(prices, budget), number=number) * 1000
        rows.append((size, first, second))
    return rows
