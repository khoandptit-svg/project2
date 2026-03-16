s = input()
words = s.split()

freq = {}

for w in words:
    if w in freq:
        freq[w] += 1
    else:
        freq[w] = 1

for w in freq:
    print(f"{w}: {freq[w]}")
