dict_av = {
    "name": "tên",
    "age": "tuổi",
    "hello":"xin chào",
}
tu_khoa=input("nhập từ khóa cần tra :")
print("nghĩa của từ",tu_khoa,"là",dict_av[tu_khoa])

#3. Truy cập phần tử — key và value
#3.1 Truy cập bằng khóa trực tiếp
student = {"name": "Khoa", "age": 18}
print(student["name"])  
print(student["age"]) 

# #3.2 Sử dụng phương thức get()
student= {"name": "Khoa", "age": 18,"school":"ptit"}
print(student.get("name"))          
print(student.get("gender"))      
print(student.get("gender", "N/A"))
print(student.get("school"))