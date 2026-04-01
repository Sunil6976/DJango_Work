#Write a Python program to show hierarchical inheritance.
class Company:
    def __init__(self,Company_name,Location,Type):
        self.Company_name=Company_name
        self.Location=Location
        self.Type=Type

class Manager(Company):
    def __init__(self, Company_name, Location, Type, Manager_name, Manager_id):
        super().__init__(Company_name, Location, Type)
        self.Manager_name=Manager_name
        self.Manager_id=Manager_id

    def show_Manager(self):
        print(f"Company name:{self.Company_name}")
        print(f"Company location:{self.Location}")
        print(f"Company Type:{self.Type}")
        
        print(f"Manager name:{self.Manager_name}")
        print(f"Manager id:{self.Manager_id}")


class Employee(Company):
    def __init__(self, Company_name, Location, Type,Employee_name,Employee_address,Employee_salary):
        super().__init__(Company_name, Location, Type)
        self.Employee_name=Employee_name
        self.Employee_address=Employee_address
        self.Employee_salary=Employee_salary

    def show_Employee(self):
        print(f"Company name is:{self.Company_name}")
        print(f"Company location:{self.Location}")
        print(f"Company Type:{self.Type}")
        
        print(f"Employee name is:{self.Employee_name}")
        print(f"Employee Address is:{self.Employee_address}")
        print(f"Employee salary:{self.Employee_salary}")

m=Manager("TCS pvt ltd","pune","IT",'chetan patil',1105)
m.show_Manager()

e=Employee('TCS pvt ltd','pune','IT','kartik','surat',35000)
e.show_Employee()


