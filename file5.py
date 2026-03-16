#Làm việc với file nhị phân (Binary Files)
with open("dataa.txt", "rb") as f:
    data = f.read()
    print("Kích thước file:", len(data), "bytes")

 #Xử lý lỗi khi làm việc với file
try:
    with open("imagine.txt", "r", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError:
    print("File không tồn tại!")