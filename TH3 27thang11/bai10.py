#10 tìm phần tử xuất hiện nhiều nhất
list = [1, 3, 2, 3, 4, 3, 2, 1]
max_count = 0
most_frequent = list[0]
for i in list :
    count = list.count(i)
    if count > max_count :
        max_count = count
        most_frequent = i
print("Phần từ xuất hiện nhiều nhất là :",most_frequent)