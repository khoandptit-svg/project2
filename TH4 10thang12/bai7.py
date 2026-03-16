#Viết hàm tìm số lớn nhất trong list không dùng hàm max().
def find_max(numbers):
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num
numbers = input("Nhập các số, cách nhau bởi dấu cách: ").split()
print("Số lớn nhất trong list là:", find_max(numbers))