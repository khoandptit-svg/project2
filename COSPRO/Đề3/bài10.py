n = int(input())
arr = list(map(int, input().split()))
max_i = None
min_i = None
for i in arr:
    if i % 2 == 0 and i % 5 == 0 :
        print(i, end=" ")
        if max_i is None or i > max_i:
            max_i = i
        elif min_i is None or i < min_i:
            min_i = i

print("\n",max_i, min_i)