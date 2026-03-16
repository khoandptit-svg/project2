n = int(input())
arr = list(map(int, input().split()))
max_i = None
min_i = None

for i in arr :
    if i % 2 == 0 and i % 5 ==0 :
        print(i, end =" ")
        if max_i is None or i > max_i :
            max_i = i
        if min_i is None or i < min_i :
            min_i = i

print( )
print(max_i, min_i)



#c2
n = int(input())
arr = list(map(int, input().split()))

result = []

for x in arr:
    if x % 2 == 0 and x % 5 ==0:
        result.append(x)

print(*result)

# Dòng 2: in max và min
print(max(result), min(result))





