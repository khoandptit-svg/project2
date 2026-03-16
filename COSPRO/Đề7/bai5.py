a, b = map(int, input().split())
if a % 2 == 0 and b % 2 == 0:
    print(a + b)
else:
    if a % 2 == 0:
        print(a - b)
    else:
        print(b - a)