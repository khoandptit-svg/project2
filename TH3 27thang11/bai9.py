#9. Loại bỏ phần tử trùng trong list nhưng giữ thứ tự
#Không dùng set trực tiếp.
list = [1,2,2,3,1]
list_ko_trung = []
for x in list :
    if x not in list_ko_trung :
        list_ko_trung.append(x)
print(list_ko_trung)