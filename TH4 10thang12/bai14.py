# Bài 14. Phân tích điểm sinh viên
# Viết 3 hàm:

# Tính điểm trung bình

# Phân loại: Giỏi – Khá – Trung bình – Yếu

# Trả về dictionary {tên: xếp loại}

def diem_trung_binh(ds_diem):
    return sum(ds_diem) / len(ds_diem)

def xep_loai(dtb):
    if dtb >= 8:
        return "Giỏi"
    elif dtb >= 6.5:
        return "Khá"
    elif dtb >= 5:
        return "Trung bình"
    else:
        return "Yếu"

def phan_tich_diem(data):
    ket_qua = {}

    for ten, ds_diem in data.items():
        dtb = diem_trung_binh(ds_diem)
        ket_qua[ten] = xep_loai(dtb)

    return ket_qua

sinh_vien = {
    "An": [8, 7.5, 9],
    "Bình": [6, 6.5, 7],
    "Chi": [4, 5, 5.5],
    "Dũng": [3, 4, 4.5]
}

print(phan_tich_diem(sinh_vien))
