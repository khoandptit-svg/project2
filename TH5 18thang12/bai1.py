# Bài 1 — Quản lý Sinh viên cơ bản
class student :
    def __init__(self,student_id,name,score):
        self.student_id = student_id
        self.name=name
        self.score=score
    def average(self):
        return sum(self.score)/len(self.score)
    def rank(self):
        average_score = self.average()
        if average_score >= 8:
            return "Giỏi"
        elif average_score >= 6.5:
            return "Khá" 
        elif average_score >= 5:
            return "Đạt"
        else:
            return "Trượt"
        def __str__(self):
            return f"ID: {self.student_id}, Name: {self.name}, Average Score: {self.average()}, Rank: {self.rank()}"
students = [
    student(1,"Nguyen Van A",[8,9,7]),
    student(2,"Tran Thi B",[6,7,6]),
    student(3,"Le Van C",[4,5,6]),
]
students.sort(key=lambda s: s.average(), reverse=True)
print("Bảng xếp hạng sinh viên theo điểm trung bình:")
for s in students:
    print(f"ID: {s.student_id}, Name: {s.name}, Average Score: {s.average()}, Rank: {s.rank()}")

        
   


