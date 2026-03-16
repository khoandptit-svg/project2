#c1
n = input()
print(n[::2]) #[stasrt:end:step]

#c2
s = input()
result = ""

for i in range(len(s)):
    if i % 2 == 0:   # index chẵn → vị trí 1,3,5,... (1-based)
        result += s[i]

print(result)
