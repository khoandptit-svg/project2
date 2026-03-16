n = int(input())
arr = list(map(int, input().split()))
tong_chan = 0
tong_le = 0
for i in arr:
    if i % 2 == 0:
        print(i, end=" ")
        tong_chan += i
print()

for i in arr:
    if i % 2 != 0:
        print(i, end=" ")
        tong_le += i
print()

print(tong_chan, tong_le)
   
    