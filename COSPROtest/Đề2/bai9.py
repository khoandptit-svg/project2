n = list(map(int, input().split()))
bội = [x for x in n if x % 5 == 0]
print(*bội)

count = len(bội)
sum_bội = sum(bội)
average = sum_bội / count
print(count, sum_bội, round(average, 2))