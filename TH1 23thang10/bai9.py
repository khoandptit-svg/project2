#9 Vận dụng rẽ nhánh nhiều cấp.
d=float(input("nhập số kWh tiêu thụ : "))
if 0 <= d <= 50 :
    tong1=d*1800
    print("tổng tiền là : ",tong1,"đ/kWh")
elif 51 <= d <= 100 :
    tong2=50*1800 + (d-50)*2000
    print("tổng tiền là : ",tong2,"đ/kWh")
else :
    tong3= 50*1800 + 50*2000 + (d-100)*2500
    print("tổng tiền là : ",tong3,"đ/kWh")
