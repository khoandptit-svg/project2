x = input()
for i in range(len(x)):
    if x[i].isupper():
        print(x[i].lower(), end="")
    else:
        print(x[i].upper(), end="")