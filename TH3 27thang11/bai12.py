s = input("Nhập chuỗi: ")

freq = {}

for tu in s:
    if tu in freq:
        freq[tu] += 1
    else:
        freq[tu] = 1

print(freq)
