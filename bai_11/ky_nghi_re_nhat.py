
"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp"""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)
    if k > n:
        return []

    total = sum(nightly[:k])
    totals = [total]

    for i in range(k, n):
        # Cộng đêm mới và trừ đêm cũ khi cửa sổ trượt sang phải
        total = total + nightly[i] - nightly[i - k]
        totals.append(total)

    return totals


def cheapest_stay(nightly, k):
    """Trả ngày nhận phòng và tổng giá rẻ nhất"""
    totals = window_totals(nightly, k)

    if not totals:
        return None

    best_day = 0
    best_total = totals[0]

    for i in range(1, len(totals)):
        # Chỉ cập nhật khi giá thấp hơn để giữ ngày sớm nhất nếu bằng giá
        if totals[i] < best_total:
            best_total = totals[i]
            best_day = i

    return best_day, best_total


def stays_within(nightly, k, budget):
    """List ngày nhận phòng có tổng giá không vượt ngân sách"""
    totals = window_totals(nightly, k)

    return [i for i in range(len(totals)) if totals[i] <= budget]


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách"""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    if k > len(nightly):
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]

    cheapest = cheapest_stay(nightly, k)
    days = stays_within(nightly, k, budget)

    day, total = cheapest

    line1 = f"{k} đêm rẻ nhất: nhận ngày {day}, tổng {total}"

    if days:
        day_list = ", ".join(str(d) for d in days)
    else:
        day_list = "không có ngày nào"

    line2 = f"Vừa ngân sách {budget}: nhận ngày {day_list}"

    return [line1, line2]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
