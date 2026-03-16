#Bài 4. Chuyển list sang set
# Viết hàm nhận vào một list, trả về set chứa các phần tử không trùng lặp.
list = input("Nhập list: ").split(",")
def list_to_set(lst):
    return set(lst)
set = list_to_set(list)
print("Danh sách sau khi loại bỏ phần tử trùng lặp:", set)