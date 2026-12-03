# Phân tích và thiết kế: GrabFood Combo Advisor

## 1. Input / Output

| Chức năng | Input | Output hợp lệ | Bẫy và thông báo |
|---|---|---|---|
| 1. Xem thực đơn | Không có | In mã, tên, giá 7 món | Không có dữ liệu nhập |
| 2. Gợi ý combo | Ngân sách nguyên 10.000–2.000.000 | Combo có tổng lớn nhất không vượt ngân sách | Không có món phù hợp: “Không có món nào vừa ngân sách.”; sai ngân sách: “Lỗi: Ngân sách phải là số nguyên từ 10.000 đến 2.000.000” |
| 3. Đếm combo | Chọn giải pháp 1/2 và ngân sách hợp lệ | In số tập món không rỗng có tổng không vượt ngân sách | Ngân sách thấp hơn món rẻ nhất: 0; menu phụ sai: “Lựa chọn không hợp lệ.”; ngân sách sai: thông báo Lỗi như trên |
| 4. Đo | Kích thước 16, 18, 20; ngân sách 150.000đ | Bảng thời gian hai giải pháp theo ms | Thời gian phụ thuộc máy và Python |
| 5. Thoát | Chọn 5 | “Chúc ngon miệng!” | Lựa chọn trống/chữ: “Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.”; số ngoài 1–5: “Lựa chọn không hợp lệ.” |

Combo là tập món không rỗng, mỗi món tối đa một phần và tổng tiền không vượt ngân sách. Hàm nghiệp vụ không đọc input và không in output.

## 2. Luồng chương trình

1. Tạo thực đơn bằng make_menu().
2. In menu chính và đọc lựa chọn.
3. Dùng match case:
   - 1: duyệt và in từng món.
   - 2: kiểm tra ngân sách, gọi best_combo, in combo hoặc thông báo không có món.
   - 3: kiểm tra menu phụ, kiểm tra ngân sách, gọi hàm đếm tương ứng.
   - 4: gọi benchmark với 16, 18, 20 món.
   - 5: in lời chào và thoát.
4. Bắt ValueError khi nhập ngân sách sai, sau đó quay lại menu.

## 3. Hai giải pháp đếm combo

### Giải pháp 1: vét cạn cây nhị phân

Mỗi món có hai lựa chọn: lấy hoặc bỏ. Với n món, thuật toán xét đủ 2^n tập con, gồm cả tập rỗng. Ở lá, chỉ đếm nếu tổng lớn hơn 0 và không vượt ngân sách. Thời gian O(2^n), bộ nhớ ngăn xếp O(n).

Cây lời gọi với ba món A, B, C:

                    []
             /             \
          bỏ A             lấy A
          /                  \
       [ ]                    [A]
      /   \                  /   \
   bỏ B   lấy B           bỏ B   lấy B
    |       |               |       |
   [ ]     [B]             [A]    [A,B]
   / \     / \             / \      / \
  [] [C] [B] [B,C]       [A] [A,C] [A,B] [A,B,C]

Mỗi tập con xuất hiện đúng một lần do mỗi món chỉ có hai quyết định độc lập.

### Giải pháp 2: quay lui tăng dần và cắt nhánh

Sắp xếp một bản sao list giá tăng dần, không sửa list gốc. Ở mỗi lời gọi, thử lần lượt các món từ vị trí start. Khi chọn một món hợp lệ, tăng biến đếm cho combo vừa tạo, rồi đệ quy với vị trí kế tiếp và ngân sách còn lại.

Nếu giá món hiện tại lớn hơn ngân sách còn lại thì dừng vòng lặp. Vì giá đã tăng dần, mọi món phía sau đều có giá không nhỏ hơn, nên không thể tạo combo hợp lệ. Nhánh bị bỏ qua chắc chắn không đóng góp kết quả.

Không cần tạo nhánh “bỏ món” riêng. Mỗi combo được tạo theo thứ tự chỉ số tăng dần, bắt đầu bằng món có chỉ số nhỏ nhất trong combo. Do đó mỗi combo chỉ được sinh đúng một lần.

Cây lời gọi minh họa ba món A, B, C theo thứ tự giá tăng dần:

                 []
             /    |    \
           [A]   [B]   [C]
          /   \
       [A,B] [A,C]
         |
      [A,B,C]

Mã giả:

    prices_sorted = sort(copy(prices))
    search(start, remaining):
        count = 0
        for i từ start đến cuối:
            nếu prices_sorted[i] > remaining:
                break
            count += 1
            count += search(i + 1, remaining - prices_sorted[i])
        return count
    return search(0, budget)

Độ sâu tối đa O(n). Số nhánh thực tế nhỏ hơn nhiều khi ngân sách nhỏ so với tổng giá thực đơn.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(2^n), xét toàn bộ tập con | Cắt nhánh khi giá vượt phần ngân sách còn lại |
| Bộ nhớ phụ | O(n) ngăn xếp | O(n) bản sao sắp xếp và ngăn xếp |
| Độ sâu đệ quy | Tối đa n | Tối đa n |
| Độ dễ đọc | Trực quan, hai nhánh lấy/bỏ | Cần hiểu thứ tự tăng dần và điều kiện break |
| Thực đơn 40 món | Không phù hợp vì 2^40 tập con | Phù hợp khi ngân sách giới hạn |

### Số đo trên môi trường thực thi

Python 3, timeit, một lần chạy mỗi kích thước, ngân sách 150.000đ:

| Số món | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 16 | 13.02 | 0.05 |
| 18 | 42.23 | 0.06 |
| 20 | 185.31 | 0.08 |

Lựa chọn: dùng giải pháp 2 cho thực đơn lớn vì cắt được các nhánh chắc chắn vượt ngân sách. Giải pháp 1 giữ lại để đối chiếu và minh họa vét cạn. Cả hai cho cùng kết quả; giải pháp 2 sắp xếp trên bản sao nên không làm đổi list giá đầu vào.
