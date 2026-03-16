
#Lấy đường dẫn thư mục đang chạy chương trình
import os

current_dir = os.getcwd()
print("Thư mục hiện tại:", current_dir)

# Thay đổi thư mục làm việc
os.chdir("D:\project\python")
print(os.getcwd())

