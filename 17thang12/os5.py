

import os

#Ghép đường dẫn an toàn
path = os.path.join("data", "students.txt")
print(path)

#Lấy tên file và thư mục
file_path = "D:/Python/data/students.txt"

print(os.path.basename(file_path))  
print(os.path.dirname(file_path))   

#Lấy phần mở rộng file
filename = "image.png"
print(os.path.splitext(filename))
