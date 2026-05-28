ton_kho = 1005
while True:
    export_pro = int(input("Nhập số lượng muốn xuất kho: "))
    if export_pro < 0:
        print(f"Không được nhập số âm, vui lòng nhập lại!")
    elif export_pro > ton_kho:
        print(f"Kho không đủ hàng, vui lòng nhập lại!")
    elif export_pro > 0 and export_pro < ton_kho:
        ton_kho -= export_pro
        print(f"Xuất kho thành công!")
        print(f"Số lượng tồn kho hiện tại: {ton_kho}")
        break