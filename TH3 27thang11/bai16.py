#16 Sắp xếp dictionary theo giá trị Hãy sắp xếp theo điểm giảm dần và in danh sách.

dict ={"Khoa":10, "Anh":8, "Ha":7, "Hieu":9}
sorted_dict = dict.items()
sorted_dict = sorted(dict.items(), key=lambda x: x[1], reverse= True)
print("Dict xếp theo điểm giảm dần:", sorted_dict)