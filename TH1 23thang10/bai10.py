#10 Vận dụng toán tử logic AND / OR
n=int(input("nhập năm : "))
if (n%400==0) or (n%4==0 and n%100!=0) :
    print("Năm nhuận")
else :
    print("Ko là năm nhuận")