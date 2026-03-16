n = int(input())
tong = 0
i = 1
while i <= n:
    if i % 3 == 0 :
        tong += i
    i += 1
print(tong)