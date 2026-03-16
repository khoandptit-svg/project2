#Đối tượng datetime – Ngày & giờ đầy đủ

from datetime import datetime

now = datetime.now()
print("Thời gian hiện tại:", now)

print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)

#Ghi log thời điểm người dùng đăng nhập, thao tác hệ thống
print(f"User login at {datetime.now()}")

