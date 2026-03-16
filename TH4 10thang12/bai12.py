# Bài 12. Chuẩn hóa dữ liệu tên
# Viết hàm nhận list các chuỗi tên (có thể viết hoa/viết thường lộn xộn).
# Trả về list mới với:
# chữ cái đầu viết hoa
# không trùng tên

def chuan_hoa_ten(ds_ten):
    ket_qua = []
    da_co = set()

    for ten in ds_ten:
        ten_chuan = ten.strip().capitalize()
        if ten_chuan not in da_co:
            ket_qua.append(ten_chuan)
            da_co.add(ten_chuan)

    return ket_qua
ds = ["an", "An", "bÌnh", "BÌNH", "  chi ", "Chi"]
print(chuan_hoa_ten(ds))


