n = int(input())
arr = list(map(int, input().split()))
le = 0
chan = 0
for i in arr :
    if i % 2 != 0 :
        le += 1
    elif i % 2 == 0 :
        chan += 1
print(le,chan)