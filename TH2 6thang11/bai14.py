list = list(map(int, input("Nhập danh sách số nguyên: ").split()))
list_lon_hon_10 = [x for x in list if x > 10]
list_lon_hon_10.sort()
print("Danh sách các số lớn hơn 10 là :",list_lon_hon_10)