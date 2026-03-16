
tuple1 = ("cat","dog","lion","tiger")
tuple2 = (1, 2, 3, 4, (5, 6, 7), 8, 9)

#Truy cập phần tử bằng chỉ số
print(tuple1[1])
print(tuple1[2])
print(tuple1[-1])

#Cắt lát (Slicing) Tuple
print(tuple1[1:7])
print(tuple1[1:9:2])

#Truy cập phần tử trong Tuple lồng nhau
print(tuple2[4])
print(tuple2[4][1])
print(tuple2[4][0])

