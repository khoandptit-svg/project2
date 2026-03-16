#C1
seconds = int(input())
minutes = seconds / 60
secs = seconds % 60
print(f"{minutes:.0f} {secs}") #làm tròn phút

#C2
seconds = int(input())
minutes = seconds // 60  #chia lấy phần nguyên
secs = seconds % 60
print(f"{minutes} {secs}")