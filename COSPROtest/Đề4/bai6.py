n = input()
for x in n :
    if x.isupper():
        print(x.lower(), end="")
    else :
        print(x.upper(),end="")