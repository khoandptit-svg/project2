#15 vòng lặp lồng nhau
n = int(input("Nhập số hàng n: "))
for i in range(1, n+1):
    for j in range (1,i+1) :
        print("*" , end="")
    print()
    