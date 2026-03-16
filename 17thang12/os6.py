#Biến môi trường (Environment Variables)

import os

if not os.path.exists("backup"):
    os.mkdir("backup")

with open("backup/log.txt", "w", encoding="utf-8") as f:
    for file in os.listdir():
        if file.endswith(".txt"):
            f.write(file + "\n")