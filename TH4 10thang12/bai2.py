#Bài 2. Đếm phần tử trong tuple
# Viết hàm nhận vào:
# một tuple
# một giá trị x
# Trả về số lần x xuất hiện trong tuple.
numbers = tuple(int(x) for x in input("Nhập các số nguyên, cách nhau bởi dấu phẩy: ").split(','))
print(numbers)
x= int(input("Nhập số nguyên x: "))
def dem_phan_tu(tuple, value):
    count = 0
    for i in tuple:
        if i == value:
            count += 1
    return count
print(f"Số lần xuất hiện của {x} trong tuple là:", dem_phan_tu(numbers, x))
