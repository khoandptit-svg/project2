#Bài 5. In dictionary dạng đẹp
# Viết hàm nhận 1 dictionary {key: value} và in ra từng cặp theo dạng:
# Copy
# key -> value
dict = {}
n = int(input("Nhập số lượng phần tử trong dictionary: "))
for i in range(n):
    key = input("Nhập key: ")
    value = input("Nhập value: ")
    dict[key] = value    
for key, value in dict.items():
    print(f"{key} -> {value}")