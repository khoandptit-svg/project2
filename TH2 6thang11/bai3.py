str = input("Nhập chuỗi : ")
str = str.lower()
nguyen_am = "aeiou"
dem_nguyen_am = 0
dem_phu_am = 0
for tu in str :
    if tu.isalpha():  
        if tu in nguyen_am:
            dem_nguyen_am += 1
        else:
            dem_phu_am += 1
print("Số nguyên âm:", dem_nguyen_am)
print("Số phụ âm:", dem_phu_am)

