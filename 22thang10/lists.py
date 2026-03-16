
#hay đổi phần tử bằng List Comprehension
mylist=[10,20,30,40,50]
mylist=[x+2 for x in mylist]
print(mylist)


#Thay đổi phần tử bằng vòng lặp
mylist1=[10,20,30,40,50,60]
for i in range (len(mylist1)) :
    mylist1[i] += (i+1)
print(mylist1)

#Duyệt các phần tử trong danh sách
animals = ["dog", "cat", "chicken", "duck", "mouse"]
for i in range(len(animals)):
    print(animals[i])