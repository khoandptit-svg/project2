n = int(input())
arr = list(map(int, input().split()))
max_i = arr[0]
min_i = arr[0]
for i in range(1 ,n):
    if arr[i] > max_i :
        max_i = arr[i]
    if arr[i] < min_i :
        min_i = arr[i]
print(max_i - min_i)