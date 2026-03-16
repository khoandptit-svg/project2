list = list(map(int, input("Nhập danh sách số nguyên: ").split()))
print(list)

tong = sum(list)
tb = tong / len(list)
so_lon_nhat = max(list)
print("Tổng các số trong danh sách là : ",tong)
print("Trung bình các số của danh sách là : ", tb)
print("Số lớn nhất trong danh sách là : ", so_lon_nhat)
