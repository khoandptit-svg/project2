list = list(map(int, input("Nhập danh sách số nguyên: ").split()))

tong_chan = 0
for i in list:
    if i % 2 == 0:
        tong_chan += i

print("Tổng các số chẵn:", tong_chan)