import random
secret = random.randint(1, 10)
while True:
    num = int(input("Đoán số (1–10): "))
    if num < secret:
        print("Số cần tìm lớn hơn")
    elif num > secret:
        print("Số cần tìm nhỏ hơn")
    else:
        print("Bạn đã đoán trúng")
        break
