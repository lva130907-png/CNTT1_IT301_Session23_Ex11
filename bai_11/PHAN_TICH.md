# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | `nightly` (list), `k` (int) | List tổng giá các cửa sổ | k > n trả `[]`, k <= 0 báo ValueError |
| `cheapest_stay` | `nightly` (list), `k` (int) | `(ngày, tổng giá)` | Không có cửa sổ trả `None`, k <= 0 báo ValueError |
| `stays_within` | `nightly` (list), `k` (int), `budget` (int) | List ngày nhận phòng vừa ngân sách | Không có ngày phù hợp trả `[]`, k <= 0 báo ValueError |
| `stay_report` | `nightly` (list), `k` (int), `budget` (int) | List hai dòng báo cáo | k > n trả một dòng thông báo, k <= 0 báo ValueError |

## 2. Quy trình bốn bước

- Tính lại từ đầu: cộng k đêm cho từng ngày nhận phòng
- Phần lặp thừa: hai cửa sổ liên tiếp có chung k - 1 đêm
- Bỏ phần lặp: cộng đêm mới và trừ đêm cũ
- Đối chiếu: so sánh kết quả cửa sổ trượt với cách tính lại bằng `sum()`

## 3. Giải thuật window_totals và lưu đồ

- B1: Kiểm tra k, nếu k <= 0 báo ValueError
- B2: Nếu k > số đêm trả `[]`
- B3: Tính tổng k đêm đầu tiên
- B4: Lưu tổng đầu tiên vào list kết quả
- B5: Duyệt các đêm tiếp theo, cộng đêm mới và trừ đêm cũ
- B6: Thêm tổng mới vào kết quả
- B7: Trả về list tổng giá

```text
Bắt đầu
   |
Kiểm tra k
   |
k <= 0? ---- Có ----> ValueError
   |
  Không
   |
k > n? ----- Có ----> Trả []
   |
  Không
   |
Tính tổng k đêm đầu
   |
Lưu tổng đầu tiên
   |
Duyệt các đêm tiếp theo
   |
Cộng đêm mới, trừ đêm cũ
   |
Lưu tổng mới
   |
Còn đêm tiếp theo?
   | Có
   └──── Quay lại
   |
  Không
   |
Trả kết quả
   |
Kết thúc
```

## 4. Chạy tay k = 3

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---:|---:|---:|---:|
| 0 | - | - | 2550 | 0 |
| 1 | 1200 | 800 | 2950 | 1 |
| 2 | 1200 | 800 | 3350 | 2 |
| 3 | 800 | 950 | 3200 | 3 |
| 4 | 750 | 1200 | 2750 | 4 |
| 5 | 750 | 1200 | 2300 | 5 |
| 6 | 800 | 800 | 2300 | 6 |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `nightly=[], k=2` | `[]` | `[]` |
| `nightly=[500,300,300,500,300,300], k=2` | `(1, 600)` | `(1, 600)` |
| `nightly=[700,700,700], k=1` | `(0, 700)` | `(0, 700)` |
| `nightly=[700], k=2` | `None` | `None` |
| `nightly=[800,900], k=0` | ValueError | ValueError |
| `nightly=[800,800,950,1200,1200,800,750,750,800,950,1300,1300,850,700], k=3` | `[2550,2950,3350,3200,2750,2300,2300,2500,3050,3550,3450,2850]` | Đúng kết quả |

## 6. Độ phức tạp, số phép cộng

- Cách tính lại: O(n × k), mỗi cửa sổ cần k - 1 phép cộng
- Cửa sổ trượt: O(n), bộ nhớ phụ O(n)
- Với n = 365.000, k = 90.000
- Cách tính lại: khoảng 24.750.090.000 phép cộng
- Cửa sổ trượt: 89.999 phép cộng ban đầu và 275.000 phép cộng khi trượt, cùng 275.000 phép trừ
- Cửa sổ trượt nhanh hơn vì chỉ cập nhật phần thay đổi giữa hai cửa sổ