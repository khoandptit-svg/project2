n = list(map(int, input().split()))
so_chan =[]

for i in n :
    if i % 2 == 0 :
        so_chan.append(i)

print(*so_chan)

tong = sum(so_chan)
print(tong)

tb = sum(so_chan) / len(so_chan)
print(round(tb,2))