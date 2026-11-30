"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""

import time


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Tạo list mới để chuẩn hóa dữ liệu, không sửa trực tiếp vào list buyers gốc
    normalized = []
    for b in buyers:
        normalized.append(b.strip().upper())

    result = []
    for b in normalized:
        # Dùng >= để lấy cả khách có số đơn bằng đúng min_orders
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if len(buyers) == 0:
        return []

    # Bước 1: Chuẩn hóa mã khách và sắp xếp để các mã giống nhau nằm cạnh nhau
    normalized = []
    for b in buyers:
        normalized.append(b.strip().upper())
    normalized.sort()

    # Bước 2: Duyệt 1 vòng từ đầu đến cuối để đếm số đơn của từng khách
    result = []
    current = normalized[0]
    count = 1

    for i in range(1, len(normalized)):
        if normalized[i] == current:
            count = count + 1
        else:
            if count >= min_orders:
                result.append(current)
            current = normalized[i]
            count = 1

    # Xét nốt nhóm khách hàng cuối cùng sau khi hết vòng lặp
    if count >= min_orders:
        result.append(current)

    return result


if __name__ == "__main__":
    # Chạy thử 6 bộ dữ liệu để kiểm tra cả hai hàm
    tests = [
        (["KH01", "KH02", "KH01"], 2),
        (["kh01", " KH01 ", "KH01"], 2),
        (["KH09", "KH02", "KH09", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["kh02", "KH01"], 1),
        (["KH01", "KH02", "KH01"], 3),
    ]

    for i in range(len(tests)):
        data, threshold = tests[i]
        print("Bộ", i + 1, "- Hàm 1:", loyal_customers(data, threshold), "| Hàm 2:", loyal_customers_fast(data, threshold))

    # Tạo 50.000 đơn của 25.000 khách (mỗi khách 2 đơn) để đo thời gian chạy
    big_buyers = []
    for i in range(25000):
        code = "KH" + str(i).zfill(5)
        big_buyers.append(code)
        big_buyers.append(code)

    t1 = time.time()
    res1 = loyal_customers(big_buyers, 2)
    t2 = time.time()
    print("Thời gian loyal_customers (50.000 đơn):", round(t2 - t1, 3), "giây")

    t3 = time.time()
    res2 = loyal_customers_fast(big_buyers, 2)
    t4 = time.time()
    print("Thời gian loyal_customers_fast (50.000 đơn):", round(t4 - t3, 3), "giây")