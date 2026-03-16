#Bài 1. Tính tổng list
# Viết hàm nhận vào một list số nguyên và trả về tổng các phần tử trong list
list = input("Nhập list số nguyên, cách nhau bởi dấu phẩy: ").split()
def  tong_list(lst):
    tong = 0
    for i in lst:
        tong += int(i)
    return tong

print("Tổng các phần tử trong list là:", tong_list(list))
