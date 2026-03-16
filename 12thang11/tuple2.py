tuple3 = ("apple","banana","dog","cat")

#Duyệt qua các phần tử trong Tuple
for a in tuple3 :
    print(a)

#Một số thao tác thường dùng với Tuple
print(len(tuple3))

numbers = (1, 2, 3, 2, 2, 3, 5, 4, 5)
print(numbers.count(2))
print(numbers.count(5))

print(tuple3.index("dog"))

#Các phép toán với Tuple
tuple4 = (1, 2, 3, "dog", "cat")
tuple5 = (4, 5, 6, "chicken", "bird")
tuple6 = tuple4 + tuple5
print(tuple6)  