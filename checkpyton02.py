defective = 0
while True:
    quantity = int(input("Nhập số lượng hàng lỗi của từng quầy : "))
    if (quantity == -1):
        print("Đã thống kê xong.")
        break
    else:
        defective += quantity
        print(f"Tổng số hàng lỗi thu hồi trong ngày là: {defective}")