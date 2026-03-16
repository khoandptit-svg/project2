x = input()
dem_p = 0
dem_P = 0
for i in range(len(x)):
    if x[i] == 'P' :
        dem_P += 1
    elif x[i] == 'p' :
        dem_p += 1
print("Số chữ P hoa: ", dem_P)
print("Số chữ p thường: ", dem_p)
print(dem_P + dem_p)
   
