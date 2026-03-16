#Tạo – xóa thư mục

from datetime import date
import os

today = date.today()
folder_name = f"log_{today}"

if not os.path.exists(folder_name):
    os.mkdir(folder_name)