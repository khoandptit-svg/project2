#cach 1
x = input()
print(x.swapcase())

#cách 2
x = input()
for i in range(len(x)):
    if x[i].isupper():
        print(x[i].lower(), end="")
    else:
        print(x[i].upper(), end="")
