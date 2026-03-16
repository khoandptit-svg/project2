#12 Dùng vòng lặp và biến tích lũy.
N=int(input("nhập số N : "))
tong=0
for m in range (1,N+1) :
    tong += m
print(f"tổng dãy từ 1 đến {N} là : ",tong)