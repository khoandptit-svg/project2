#Đọc toàn bộ nội dung
f = open("dataa.txt", "r", encoding="utf-8")
content = f.read()
print(content)
f.close() 

#Đọc từng dòng
f = open("dataa.txt", "r", encoding="utf-8")
for line in f:
    print(line.strip())   
f.close()