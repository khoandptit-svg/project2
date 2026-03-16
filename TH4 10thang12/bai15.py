# Bài 15. So khớp dữ liệu hai hệ thống
# Viết hàm nhận:
# set ID sinh viên đã nộp bài
# set ID sinh viên trong danh sách lớp
# Trả về tuple gồm:
# SV đã nộp
# SV chưa nộp

def so_khop_sinh_vien(da_nop, danh_sach_lop):
    sv_da_nop = da_nop & danh_sach_lop
    sv_chua_nop = danh_sach_lop - da_nop

    return sv_da_nop, sv_chua_nop

da_nop = {101, 102, 104}
danh_sach_lop = {101, 102, 103, 104, 105}

ket_qua = so_khop_sinh_vien(da_nop, danh_sach_lop)
print(ket_qua)
