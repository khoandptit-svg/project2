#tam giác vuông trái
n = int(input("Nhập số hàng n: "))
for i in range(1, n+1):
    for j in range (1,i+1) :
        print("*" , end="")
    print()



#tam giác ngược vuông phải
n = int(input("Nhập số hàng n: "))
for i in range(1, n+1):
    for j in range (1,i+1) :
        print("" , end="")
    for k in range (n-i+1):
        print("*",end="")
    print()

#tam giác đều
n = int(input("Nhập số hàng n: "))
for i in range(n):
    for j in range (n-i+1) :
        print(" ", end="")
    for k in range (2*i+1):
        print("*",end="")
    print()


    

