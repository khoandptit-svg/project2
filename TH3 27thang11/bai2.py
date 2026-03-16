#2. Đếm số lần xuất hiện

#cách 1
list = ["hello","dog","cat","hello","tiger","dog"]
print("Số lần xuất hiện của hello là :",list.count("hello"))
print("Số lần xuất hiện của cat là :",list.count("cat"))
print("Số lần xuất hiện của dog là :",list.count("dog"))
print("Số lần xuất hiện của tiger là :",list.count("tiger"))


#cách 2
lst = ["apple", "banana", "apple", "orange", "banana", "apple"]
s = input("Nhập chuỗi cần đếm: ")
dem = 0
for x in lst:
    if x == s:
        dem += 1
print("Số lần xuất hiện:", dem)

