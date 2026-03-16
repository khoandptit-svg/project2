n = list(map(int, input().split()))
n.reverse()
print(*n)
for i in n :
    if 30 <= i <= 50 :
        print(i, end=" ")