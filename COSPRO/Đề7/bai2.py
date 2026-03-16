s = input()
upper_cnt, lower_cnt, digit_cnt = 0, 0, 0
for char in s:
    if char.isupper():
        upper_cnt += 1
    elif char.islower():
        lower_cnt += 1
    elif char.isdigit():
        digit_cnt += 1
print(upper_cnt, lower_cnt, digit_cnt)