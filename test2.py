#tìm số lớn nhất chia hết cho 3 trong 10 số nguyên dương đầu tiên
list = [1,2,3,4,5,6,7,8,9,10]
max_div3 = -1
for num in list:
    if num % 3 == 0 and num > max_div3:
        max_div3 = num
if max_div3 != -1:
    print("Số lớn nhất chia hết cho 3 là:", max_div3)
else:
    print("Không có số nào chia hết cho 3 trong danh sách.")

    