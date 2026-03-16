# arr = list(map(int, input().split()))
# for x in arr:
#     if x < 0:
#         arr.remove(x)
# print(*arr)

arr = list(map(int, input().split()))
new_arr = []

for x in arr:
    if x >= 0:
        new_arr.append(x)

print(*new_arr)
