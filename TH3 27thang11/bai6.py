#6. Đảo ngược list
#Không dùng hàm reverse() hoặc [::-1], hãy đảo ngược thủ công.
list = [1,2,3,4,5,6]
new_list = []
for i in range (len(list)-1,-1,-1):
    new_list.append(list[i])
print("list đảo ngược là :",new_list)