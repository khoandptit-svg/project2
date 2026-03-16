#Đối tượng date – Làm việc với ngày

from datetime import date

d = date(2025, 5, 20)
print(d)

today = date.today()
print("Hôm nay là:", today)

print(today.year)
print(today.month)
print(today.day)