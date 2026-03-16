
from datetime import datetime
#So sánh ngày giờ
deadline = datetime(2025, 6, 1)
now = datetime.now()

if now > deadline:
    print("Đã quá hạn!")
else:
    print("Còn thời gian nộp bài.")

#Ghi log thời gian chạy chương trình vào file
from datetime import datetime

with open("log.txt", "a", encoding="utf-8") as f:
    f.write(f"Chạy lúc: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")