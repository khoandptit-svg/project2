
def menu():
    print("===== TỪ ĐIỂN ANH VIỆT =====")
    print("1 - Tra từ điển")
    print("2 - Thêm từ điển")
    print("3 - Xóa từ điển")
    print("4 - Thoát chương trình")

def tra_tu(tudien):
    while True:
        tu = input("Nhập từ tiếng Anh cần tra (hoặc nhập 0 để quay lại): ").lower()
        if tu == "0":
            break
        elif tu in tudien:
            print(f" Nghĩa tiếng Việt của '{tu}' là: {tudien[tu]}")
        else:
            print("Không tìm thấy từ này trong từ điển.")

        tiep = input("Bạn có muốn tra tiếp không? (y/n): ").lower()
        if tiep != 'y':
            break

def them_tu(tudien):
    while True:
        tu = input("Nhập từ tiếng Anh cần thêm (hoặc nhập 0 để quay lại): ").lower()
        if tu == "0":
            break
        if tu in tudien:
            print("Từ này đã có trong từ điển!")
        else:
            nghia = input("Nhập nghĩa tiếng Việt: ")
            tudien[tu] = nghia
            print("Đã thêm thành công!")

        tiep = input("Bạn có muốn thêm tiếp không? (y/n): ").lower()
        if tiep != 'y':
            break

def xoa_tu(tudien):
    while True:
        tu = input("Nhập từ tiếng Anh muốn xóa (hoặc nhập 0 để quay lại): ").lower()
        if tu == "0":
            break
        if tu in tudien:
            del tudien[tu]
            print("Đã xóa thành công!")
        else:
            print("Không tìm thấy từ cần xóa.")
    
        tiep = input("Bạn có muốn xóa thêm không? (y/n): ").lower()
        if tiep != 'y':
            break

def danhsachtu():
    tudien = {
        "hello": "xin chào",
        "apple": "quả táo",
        "book": "quyển sách",
        "computer": "máy tính"
    }

    while True:
        menu()
        chon = input("Chọn chức năng (1-4): ")
        
        if chon == "1":
            tra_tu(tudien)
        elif chon == "2":
            them_tu(tudien)
        elif chon == "3":
            xoa_tu(tudien)
        elif chon == "4":
            print("Cảm ơn bạn đã sử dụng TỪ ĐIỂN ANH VIỆT! Hẹn gặp lại ")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!")

danhsachtu()





        
