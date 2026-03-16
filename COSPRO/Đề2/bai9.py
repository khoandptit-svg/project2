
arr = list(map(int, input().split()))

bội = [x for x in arr if x % 5 == 0]

print(*bội)

count = len(bội)
tổng = sum(bội)
average = tổng / count

print(count, tổng, round(average, 2))

# * cho list thành dạng thường ko []