def sum (*number):
    tong = 0
    for num in number :
        tong += num
    print("tổng số là:",tong)
    return tong

def kiemtraCL(sum):
    if sum % 2 == 0 :
        print("là số chẵn")
    else :
        print("Là số lẻ")

def kiemtraAD(sum):
    if sum > 0 :
        print("Là số dương")
    else : 
        print("là số âm")

tong = sum(12,3,2,1)
kiemtraCL(tong)
kiemtraAD(tong)

