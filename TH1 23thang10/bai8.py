#8 Thực hành if / elif / else.
p=float(input("nhập điểm TB :"))
if p > 10 :
    print("Bạn phải nhập điểm TB trong khoảng từ 0 đến 10")
elif p >= 9 :
    print("Giỏi")
elif p >= 6.5 :
    print("Khá")
elif p >= 5 :
    print("Trung bình")
else :
    print("Yếu")