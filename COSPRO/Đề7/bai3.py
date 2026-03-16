#tam giac vuong phải
n = int(input())
for i in range(1, n + 1):
    print(" " * (n-i) + "*" * i)

#tam giac vuong trai
n = int(input())
for i in range(1, n + 1):
    print("*" * i)

# tam giac can
n = int(input())
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2*i - 1))

#ngược vuông trái
n = int(input())
for i in range(n, 0, -1):
    print("*" * i)

#ngược vuông phải
n = int(input())
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * i)

#ngược cân
n = int(input())
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * (2*i - 1))
