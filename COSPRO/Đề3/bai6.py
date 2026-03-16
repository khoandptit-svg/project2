n = int(input())

# Dòng 1: ABC...
for i in range(n):
    print(chr(ord('A') + i), end='')
print()

# Dòng 2: ...XYZ
for i in range(26 - n, 26):
    print(chr(ord('A') + i), end='')
print()

# Dòng 3: abc...
for i in range(n):
    print(chr(ord('a') + i), end='')
print()

# Dòng 4: ...xyz
for i in range(26 - n, 26):
    print(chr(ord('a') + i), end='')
