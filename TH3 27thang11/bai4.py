#4. Kiểm tra phần tử có trong tuple hay không
tuple = (10,20,30,40,50)
num = int(input("Nhập số cần kiểm tra trong tuple:"))
if num in tuple :
    print( num ,"có trong tuple")
else :
    print( num ,"ko trong tuple")