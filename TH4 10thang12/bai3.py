#Bài 3. Kiểm tra phần tử
# Viết hàm kiểm tra xem một giá trị có tồn tại trong list hay không.
# Nếu có trả về True, không có trả về False.
list = input("Nhập list: ").split(",")
x = input("Nhập số nguyên x: ")
def ktra_giatri(lst, value):
    return value in lst
print("Kết quả kiểm tra:", ktra_giatri(list, x))

