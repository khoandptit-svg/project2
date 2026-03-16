#Sử dụng with open() – Cách mở file an toàn
with open("dataa.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())