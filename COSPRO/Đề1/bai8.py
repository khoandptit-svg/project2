n = int(input())
arr = list(map(int, input().split()))

max_val = arr[0]
min_val = arr[0]

for i in range(1, n):
    if arr[i] > max_val:
        max_val = arr[i]
    if arr[i] < min_val:
        min_val = arr[i]

print(max_val - min_val)
