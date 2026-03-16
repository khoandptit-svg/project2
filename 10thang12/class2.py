class Champion:
    def __init__(self,name,role,contry):
        self.name = name
        self.role = role
        self.contry = contry
    def thong_tin(self):
        print(f"Champion {self.name} là một {self.role} đến từ {self.contry}")

yasuo = Champion("Yasuo","Mid","Ionia")
yasuo.thong_tin()

vayne = Champion("Vayne","Top","Demacia")
vayne.thong_tin()

aatrox = Champion("Aatrox","Top","Shurima")
aatrox.thong_tin()

