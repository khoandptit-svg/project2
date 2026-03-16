s1 = list(map(int, input().split()))
s2 = list(map(int, input().split()))
for i in s1 :
    if i in s2 :
        print(i, end=" ")