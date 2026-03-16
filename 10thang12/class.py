class Student:
    #định nghĩa các thuộc tính lớp - đối tượng
    def __init__(self, name, age,code):
        self.name = name
        self.age = age
        self.ma = code
    #định nghĩa thuộc tính thông tin
    def thong_tin(self):
        print(f"Xin chào {self.name},bạn năm nay {self.age}")

#tạo ra đối tượng cụ thể từ lớp 
khoa = Student("Khoa", 18, 111)
khoa.thong_tin()

lan = Student("Lan", 19, 112)
lan.thong_tin()