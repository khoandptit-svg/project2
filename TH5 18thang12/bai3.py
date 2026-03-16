#bai3. Quản lý nhân viên
class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    def calc_salary(self):
        return self.base_salary
    
class FullTimeEmployee(Employee):
    def __init__(self, name, base_salary, allowance):
        super().__init__(name, base_salary)
        self.allowance = allowance

    def calc_salary(self):
        return super().calc_salary() + self.allowance
    
class PartTimeEmployee(Employee):
    def __init__(self, name, hours_worked, rate):
        super().__init__(name,0) 
        self.hours_worked = hours_worked
        self.rate = rate

    def calc_salary(self):
        return self.hours_worked * self.rate
    
employees = [
    FullTimeEmployee("Liem", 5000, 1000),  
    PartTimeEmployee("Ha", 80, 20),
    FullTimeEmployee("Ngan", 6000, 1500),
    PartTimeEmployee("Dat", 60, 25),
]
total_salary = sum(emp.calc_salary() for emp in employees)
print(f"Tổng quỹ lương công ty: {total_salary}")

employees.sort(key=lambda emp: emp.calc_salary(), reverse=True)
print("Top 3 nhân viên có lương cao nhất:")
for nhan_vien in employees[:3]:
    print(f"{nhan_vien.name}: {nhan_vien.calc_salary()}")