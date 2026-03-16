list = list(map(int, input("Nhập danh sách số nguyên: ").split()))
list_khong_trung = []
for x in list:
    if x not in list_khong_trung:
        list_khong_trung.append(x)

print("Danh sách sau khi loại bỏ phần tử trùng:", list_khong_trung)