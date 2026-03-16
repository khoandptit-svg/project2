list = list(map(int, input().split()))
so_chan = []

for so in list:
    if so % 2 == 0:
        so_chan.append(so)

for so in so_chan:
    print(so, end=' ')
print()

tong = sum(so_chan)
print(tong)

trung_binh = tong / len(so_chan) 
print(f"{trung_binh:.2f}")
    



