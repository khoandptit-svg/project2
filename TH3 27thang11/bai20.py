matrix = [
   [2,1,3],
   [8,5,12],
   [7,10,9]
]

tong_dg_cheo_chinh = 0
for i in range(len(matrix)):
    tong_dg_cheo_chinh += matrix[i][i]
print("Tổng đường chéo chính là :",tong_dg_cheo_chinh)

n = len(matrix)
tong_dg_cheo_phu = 0
for i in range(n):
    tong_dg_cheo_phu += matrix[i][n - 1 - i]
print("Tổng đường chéo phụ là :",tong_dg_cheo_phu)  

tuple_matrix = tuple(tuple(row)for row in matrix)
print("Ma trận dạng tuple của tuple:", tuple_matrix)

