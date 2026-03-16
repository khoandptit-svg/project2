# Bài 9. Gộp hai dictionary
# Viết hàm nhận vào hai dictionary.
# Nếu trùng key thì cộng giá trị, nếu không thì giữ nguyên.
def merge_dict(d1, d2):
    result = d1.copy()   # tránh sửa trực tiếp d1
    for key, value in d2.items():
        if key in result:
            result[key] += value
        else:
            result[key] = value
    return result
dict1 = {'a': 2, 'b': 3, 'c': 5}
dict2 = {'b': 4, 'c': 1, 'd': 7}
print("Dictionary sau khi gộp:", merge_dict(dict1, dict2))
