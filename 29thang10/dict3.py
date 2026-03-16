def menu():
    print("===== TỪ ĐIỂN ANH - VIỆT =====")
    print("1 - Tra từ điển")
    print("2 - Thêm từ điển")
    print("3 - Xóa từ điển")
    print("4 - Thoát chương trình")

tudien = {
    "hello": "xin chào",
    "goodbye": "tạm biệt",
    "cat": "mèo",
    "dog": "chó",
    "name": "tên",
}

while True:
    menu()
    lua_chon = input("Chọn chức năng (1-4): ")

    if lua_chon == "1":
        while True:
            tu = input("\nNhập từ tiếng Anh cần tra (0 để quay lại): ").lower()
            if tu == "0":
                break
            if tu in tudien:
                print(f"Nghĩa tiếng Việt: {tudien[tu]}")
            else:
                print("Không tìm thấy từ này trong từ điển.")
            
            tieptuc = input("Bạn có muốn tra tiếp không? (y/n): ").lower()
            if tieptuc != "y":
                break

    elif lua_chon == "2":
        while True:
            tu = input("\nNhập từ tiếng Anh muốn thêm (0 để quay lại): ").lower()
            if tu == "0":
                break
            if tu in tudien:
                print("Từ này đã có trong từ điển!")
            else:
                nghia = input("Nhập nghĩa tiếng Việt: ")
                tudien[tu] = nghia
                print("Đã thêm thành công!")
            
            tieptuc = input("Bạn có muốn thêm tiếp không? (y/n): ").lower()
            if tieptuc != "y":
                break

    elif lua_chon == "3":
        while True:
            tu = input("\nNhập từ tiếng Anh muốn xóa (0 để quay lại): ").lower()
            if tu == "0":
                break
            if tu in tudien:
                del tudien[tu]
                print("Đã xóa thành công!")
            else:
                print("Không tìm thấy từ cần xóa.")
            
            tieptuc = input("Bạn có muốn xóa thêm không? (y/n): ").lower()
            if tieptuc != "y":
                break

    elif lua_chon == "4":
        print("\nCảm ơn bạn đã sử dụng TỪ ĐIỂN ANH VIỆT! ")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn (1–4).\n")
