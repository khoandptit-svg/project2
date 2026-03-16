#Tạo – xóa thư mục

import os

for file in os.listdir():
    if file.endswith(".txt"):
        os.rename(file, file.replace(".txt", ".bak"))
