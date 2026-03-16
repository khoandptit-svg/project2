#c1
arr = list(map(int, input().split()))
arr.reverse()
print(*arr)
for i in arr :
    if 30 <= i <= 50 :
        print(i, end=" ")

#c2
arr = list(map(int, input().split()))
print(*arr[::-1])
for i in arr :
    if 30 <= i <= 50 :
        print(i, end=" ")