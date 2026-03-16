string = input()
n = input()
if n in string:
    string = string.replace(n, "")
print(string)