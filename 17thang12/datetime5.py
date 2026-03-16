from datetime import date

today = date.today()
print("Hôm nay là:", today)

#Tính toán thời gian – timedelta
#Cộng / trừ ngày
from datetime import timedelta

today = date.today()
next_week = today + timedelta(days=7)
print("Tuần sau:", next_week)

#Trừ hai thời điểm 
from datetime import datetime, timedelta
start = datetime(2025, 5, 1)
end = datetime(2025, 5, 20)

delta = end - start
print("Số ngày:", delta.days)


