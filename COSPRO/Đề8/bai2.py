numbers = map(int, input().split())
total_even = 0
for x in numbers:
    if x % 2 == 0:
        total_even += x
print(total_even)