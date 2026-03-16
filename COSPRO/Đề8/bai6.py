#c1 theo gợi ý
n = int(input())
total = 0
while n > 0 :
    total += n % 10
    n //= 10
print(total)

#c2
n = input()
print(sum(map(int,n)))

#c3
n = input()
total = 0
for i in n :
    total += int(i)
print(total)