n = int(input())
arr = list(map(int, input().split()))

odd_sum = 0
even_sum = 0

# Dòng 1: số lẻ
for x in arr:
    if x % 2 != 0:
        print(x, end=' ')
        odd_sum += x
print()

# Dòng 2: số chẵn
for x in arr:
    if x % 2 == 0:
        print(x, end=' ')
        even_sum += x
print()

# Dòng 3: tổng số lẻ và tổng số chẵn
print(odd_sum, even_sum)
