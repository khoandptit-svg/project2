s = input().strip()    # .strip xóa khoảng trắng đầu cuối
upper_cnt = 0
lower_cnt = 0
digit_cnt = 0
for ch in s:
    if ch.isupper() :
        upper_cnt += 1
    elif ch.islower():
        lower_cnt += 1
    elif ch.isnumeric():
        digit_cnt += 1
print(upper_cnt, lower_cnt, digit_cnt)