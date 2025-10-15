class Employee:
     def __init__(self,name,salary):
          self.name = name
          self.__salary = salary

     def show_salary(self):
          print("Salary:",self.__salary)

emp=Employee("Madhu",100000)
print(emp.name)
emp.show_salary()
# print(emp.__salary)
