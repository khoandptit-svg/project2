#Đọc toàn bộ nội dung
f = open("dataa.txt", "r", encoding="utf-8")
content = f.read()
print(content)
f.close() 

#Đọc từng dòng
file = open("dataa.txt", "r", encoding="utf-8")
for line in file:
    print(line.strip()) 
file.close()

#Dùng readline() hoặc readlines()
filee = open("dataa.txt", "r", encoding="utf-8")
print(filee.readline())      
print(filee.readlines())     
filee.close()