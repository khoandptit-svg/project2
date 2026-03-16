# Bài 10. Lọc số theo điều kiện
# Viết hàm nhận vào list số nguyên và trả về list mới chỉ gồm các số:
# chẵn
# lớn hơn 10

def loc_chan_lon10(lst):
    result = []
    for x in lst:
        if x % 2 == 0 and x > 10:
            result.append(x)
    return result
list = list(map(int, input("Nhập các số nguyên, cách nhau bởi dấu cách: ").split()))
print("Các số chẵn lớn hơn 10 trong list:", loc_chan_lon10(list))
