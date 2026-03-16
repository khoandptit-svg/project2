list = [(1,2),(3,4),(5,6),(7,8),(9,10)]
sum_x = 0
sum_y = 0

for x,y in list:
    sum_x += x
    sum_y += y

print("Trung bình x là :",sum_x/len(list))
print("Trung bình y là :",sum_y/len(list))
      