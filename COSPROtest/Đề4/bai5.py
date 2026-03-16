x = input()
for i in x:
    if x[i].isupper():
        print(x[i].lower(), end="")
    else:
        print(x[i].upper(), end="")