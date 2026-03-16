from datetime import datetime

#Định dạng ngày giờ – strftime()
now = datetime.now()
formatted = now.strftime("%d/%m/%Y %H:%M:%S")
print(formatted)

#Chuyển chuỗi → datetime (strptime)
date_str = "20/05/2025 14:30"
dt = datetime.strptime(date_str, "%d/%m/%Y %H:%M")
print(dt)

