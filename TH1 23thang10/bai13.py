#13 Kết hợp for + if.
n = int(input("Nhập số lượng số nguyên: "))
count = 0
for i in range(n):
    x = int(input(f"Nhập số thứ {i+1}: "))
    if i % 2 == 0:
        count += 1
print("Có", count, "số chẵn.")