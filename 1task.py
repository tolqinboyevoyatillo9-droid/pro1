class Employee:
    def __init__(self,name:str,salary:int)->None:
        self.name=name
        self.salary=salary
    def get_task(self):
        pass
    def calculate_salary(self)->float:
        return self.salary

class Worker(Employee):
    def __init__(self,name:str,salary:int)->None:
        super().__init__(name,salary)
    def calculate_salary(self):
        return self.salary
    def get_task(self):
        return "Umumiy ishlab chiqarish ishlarini bajarad"
class Programmer(Employee):
    def __init__(self,name:str,salary:int)->None:
        super().__init__(name,salary)
    def get_task(self):
        return "Kod yozadi va dastur yaratad"
    def calculate_salary(self)->float:
        return self.salary+self.salary*20/100
class Accountant(Employee):
    def __init__(self,name:str,salary:int)->None:
        super().__init__(name,salary)
    def get_task(self)->str:
        return "Hisob-kitob va moliyani yuritadi"
    def calculate_salary(self):
        return self.salary+self.salary*15/100
# Klassdan foydalanish
ishchi = Worker("Ali", 3_000_000)
print(ishchi.get_task())
# Umumiy ishlab chiqarish ishlarini bajaradi

print(ishchi.calculate_salary())
# # 3000000

dasturchi = Programmer("Bekzod", 10_000_000)
print(dasturchi.get_task())
# Kod yozadi va dastur yaratadi

print(dasturchi.calculate_salary())
# 12000000

buxgalter = Accountant("Malika", 8_000_000)
print(buxgalter.get_task())
# Hisob-kitob va moliyani yuritadi

print(buxgalter.calculate_salary())
9200000