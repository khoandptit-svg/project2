#Thêm và xóa phần tử trong Set
#Thêm phần tử
fruits = {"apple","banana","cherry"}
fruits.add("orange")
print(fruits)

fruits.update(["mango","strawbery"])
print(fruits)

#xóa phần tử
fruits2 = {"apple", "banana", "cherry"}

fruits2.remove("banana")
fruits2.discard("orange")  
print(fruits2)

fruits2.clear()
print(fruits2)