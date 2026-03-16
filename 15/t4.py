x = int(input("nhap so nguyen duong n : "))
if x > 0 :
    print(x)
else :
    print("ket thuc")

tong=0
for i in range (1,x+1) :
    tong += i
print("tong tu 1 den x :",tong)

if tong % 2 == 0 :
    print("tong là so chan")
else :
    print("tong la so le")





 