x = input("문자열을 입력하세요 : ")
for i in range(len(x)):
    if x[i].isupper():
        print(x[i].lower(), end="")
    else:
        print(x[i].upper(), end="")