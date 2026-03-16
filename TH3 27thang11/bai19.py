num = [1, 2, 5, 7, 10]
N = 13

num.sort()
left = 0
right = len(num) - 1

cap_gan_nhat = (num[0], num[1])  
khoang_cach_tot = (num[0] + num[1] - N) ** 2 

while left < right:
    total = num[left] + num[right]
    khoang_cach = (total - N) * (total - N)  

    if khoang_cach < khoang_cach_tot:
        khoang_cach_tot = khoang_cach
        cap_gan_nhat = (num[left], num[right])

    if total < N:
        left += 1
    else:
        right -= 1

print("Cặp gần nhất:", cap_gan_nhat)



