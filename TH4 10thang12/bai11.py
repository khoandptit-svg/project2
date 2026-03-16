# Bài 11. Nhóm phần tử theo giá trị
# Viết hàm nhận list số nguyên và trả về dictionary:

# số : [các vị trí xuất hiện]

def nhom_theo_gia_tri(lst):
    ket_qua = {}
    for i in range(len(lst)):
        gia_tri = lst[i]
        if gia_tri not in ket_qua:
            ket_qua[gia_tri] = []
        ket_qua[gia_tri].append(i)
    return ket_qua
list = list(map(int, input("Nhập các số nguyên, cách nhau bởi dấu cách: ").split()))
print("Nhóm các chỉ số theo giá trị trong list:", nhom_theo_gia_tri(list))
