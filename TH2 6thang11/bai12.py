list = list(map(int, input("Nhập danh sách số nguyên: ").split()))

if len(list) == 0:
    print("Danh sách rỗng!")
else:    
    dem_so_phan_tu_nhieu_nhat = list[0]
    phan_tu_nhieu_nhat = list.count(dem_so_phan_tu_nhieu_nhat)

for i in list:
    if list.count(i) > dem_so_phan_tu_nhieu_nhat:
        dem_so_phan_tu_nhieu_nhat = list.count(i)
        phan_tu_nhieu_nhat = i

print("Phần tử xuất hiện nhiều nhất là:", phan_tu_nhieu_nhat)
print("Số lần xuất hiện:", dem_so_phan_tu_nhieu_nhat)