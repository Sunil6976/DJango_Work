# Write a Python program to create a class and access its properties using an object. 
class Employee:
    def __init__(self,name,id,Department,salary,city):
        self.name=name
        self.id=id
        self.Department=Department
        self.salary=salary
        self.city=city 

    def access(self):
        print(f"Employee name is: {self.name}")
        print(f"Employee id is: {self.id}")
        print(f"Employee Department: {self.Department}")
        print(f"Employee salary is: {self.salary}")
        print(f"Employee city: {self.city}")

e=Employee("Ganesh",1107,"IT",42700,"Mumbai")
e.access()
