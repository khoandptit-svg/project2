# Bài 6. Loại bỏ phần tử trùng (giữ thứ tự)
# Viết hàm nhận vào list và trả về list mới không trùng phần tử nhưng giữ nguyên thứ tự.
def unique_list(lst):
    result = []
    for x in lst:
        if x not in result:
            result.append(x)
    return result
list = input("Nhập các phần tử, cách nhau bởi dấu cách: ").split()
print("List sau khi loại bỏ phần tử trùng:", unique_list(list))
