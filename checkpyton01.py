in_stock = int(input("Nhập số lượng tồn kho "))
if(in_stock >=50 ):
    print("Hàng đầy kho")
elif(10 <= in_stock < 50):
    print("Tình trạng : Mức an toàn")
else:
    print("Tình trạng : Sắp hết hàng cần báo cáo nhập thêm ")    