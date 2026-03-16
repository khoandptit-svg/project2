n = int(input())

# Tăng dần
for i in range(1, n + 1):
    print("*" * i, end=" ")

# Giảm dần
for i in range(n - 1, 0, -1):
    print("*" * i, end=" ")


