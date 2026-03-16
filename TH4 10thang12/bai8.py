# Bài 8. Đếm tần suất
# Viết hàm nhận vào list và trả về dictionary đếm số lần xuất hiện của mỗi phần tử.
def dem_tan_suat(lst):
    dict = {}
    for x in lst:
        if x in dict:
            dict[x] += 1
        else:
            dict[x] = 1
    return dict
list = input("Nhập các phần tử, cách nhau bởi dấu cách: ").split()
print("Tần suất xuất hiện của các phần tử:", dem_tan_suat(list))
