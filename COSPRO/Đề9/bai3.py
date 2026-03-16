nums = map(int, input().split())
groups = {0: [], 1: [], 2: []}
for x in nums:
    remainder = x % 3
    groups[remainder].append(x)
print(groups)