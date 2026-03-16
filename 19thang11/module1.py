#Phạm vi biến (Variable Scope)
x = 10  #biến toàn cục
def show_number():
    y = 5  #biến cục bộ
    print("Trong hàm:", x + y)

show_number()
print("Ngoài hàm:", x)

#Module
import math 
print(math.sqrt(25))
print(math.pi)
print(math.pow(3,6))

#Import với bí danh (alias):
import math as m
print(m.pow(2, 3)) 
print(m.sqrt(36))

#Import một phần cụ thể:
from math import sqrt, pi
print(sqrt(25))
print(pi)