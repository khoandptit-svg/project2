# mylist = [10, 20, 30, 40, 50]
# mylist = list(map(lambda x: x + 2, mylist))
# print(mylist)


# Tính tổng các phần tử trong List
# from functools import reduce
# mylist = [10, 20, 30, 40, 50]
# sum_list = reduce(lambda x, y: x + y, mylist)  
# print(sum_list)

#Thay đổi phần tử trong List bằng cách sử dụng hàm zip
list1 = [10, 20, 30]
list2 = [1, 2, 3]
result = [x + y for x, y in zip(list1, list2)]
print(result)