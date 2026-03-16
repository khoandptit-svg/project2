#Duyệt file và thư mục

import os

for item in os.listdir():
    if os.path.isfile(item):
        print("File:", item)
    elif os.path.isdir(item):
        print("Folder:", item)


#Duyệt file và thư mục
count = 0
for file in os.listdir():
    if file.endswith((".jpg", ".png")):
        count += 1

print("Số ảnh:", count)

