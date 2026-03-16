x = input("Nhập chuỗi ký tự : ")
n = 0
m = 0
for i in range(len(x)):
    if x[i].isupper():
        n += 1
    else:
        m += 1
print("Số chữ hoa: ", n)
print("Số chữ thường: ", m)