string = input("Nhập chuỗi : ")
print("Độ dài chuỗi là :", len(string))
print("Số lần xuất hiện của mỗi kí tự trong chuỗi : ")
for tu in sorted(set(string)):
    print(tu,"xuất hiện",string.count(tu),"lần")