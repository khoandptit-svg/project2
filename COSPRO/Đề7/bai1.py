name = input()
math, eng = map(int, input().split())
total = math + eng
avg = total / 2
print(f"{name:>10}{math:>10}{eng:>10}{total:>10}{avg:>10}")