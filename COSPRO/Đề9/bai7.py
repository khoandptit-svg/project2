arr = list(set(map(int, input().split())))
arr.remove(max(arr))
print(max(arr))
