#functions
def hello() :
    print("xin chào Khoa")
hello()

#Truyền tham số (Parameters) vào hàm
def say_hi(name) :
    print("xin chào", name)
say_hi("Khoa")
say_hi("Ha")

#Nhiều tham số:
def tong(a,b):
    print("Tổng 2 số là :", a+b )
tong(12,11)

# Tham số mặc định:
def chao(name="bạn") :
    print("Xin chào", name)
chao()
chao("Khoa")