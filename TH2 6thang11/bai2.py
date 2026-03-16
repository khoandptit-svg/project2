string = input("Nhập chuỗi : ")
string = string.lower()
if string == string[::-1] :
    print("Có đối xứng")
else :
    print("Ko đối xứng")
