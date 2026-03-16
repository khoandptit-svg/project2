#Ví dụ thực tế tổng hợp

#Ghi log thời gian chạy chương trình vào file
from datetime import datetime

with open("log.txt", "a", encoding="utf-8") as f:
    f.write(f"Chạy lúc: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")

#Tính tuổi người dùng
from datetime import date

birth_year = int(input("Nhập năm sinh: "))
age = date.today().year - birth_year
print("Tuổi của bạn là:", age)