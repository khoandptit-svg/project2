n = int(input())
for i in range(n, 0, -1): #(số n cần , số bắt đầu, bước nhảy)
    for j in range(1, i + 1):
        print(j, end=' ')
    print()