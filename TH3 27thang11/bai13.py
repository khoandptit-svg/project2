list1 = list(map(int,input("Nhập danh sách 1 : ").split()))
set1 = set(list1)
print(set1)

list2 = list(map(int,input("Nhập danh sách 2 : ").split()))
set2 = set(list2)
print(set2)

giao = set1 & set2
hop = set1 | set2
hieu = set1 - set2

print("Giao 2 tập hợp :",giao)
print("Hợp 2 tập hợp :",hop)
print("Hiệu 2 tập hợp :",hieu)