# Bài 13. Gộp dữ liệu dạng tuple
# Viết hàm nhận list tuple dạng (id, value).
# Nếu trùng id thì gộp value vào tuple

def gop_du_lieu(data):
    temp = {}

    for i, v in data:
        if i not in temp:
            temp[i] = []
        temp[i].append(v)

    result = []
    for i in temp:
        result.append((i, tuple(temp[i])))

    return result

data = [(1, 'a'), (2, 'b'), (1, 'c'), (2, 'd'), (3, 'e')]
print(gop_du_lieu(data))


