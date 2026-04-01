#Write a Python program to show hybrid inheritance.
class Company:
    def __init__(self,company_name):
        self.company_name=company_name

class Manager(Company):
    def __init__(self, company_name,Manager_name):
        Company.__init__(self,company_name)
        self.Manager_name=Manager_name

class Employee(Company):
    def __init__(self, company_name,Employee_name):
        Company.__init__(self,company_name)
        self.Employee_name=Employee_name

class TeamLeader(Manager,Employee):
    def __init__(self, company_name, Manager_name, Employee_name, Leader_name):
        Manager.__init__(self,company_name,Manager_name)
        Employee.__init__(self,company_name,Employee_name)
        self.Leader_name=Leader_name

    def show(self):
        print(f"Company name:{self.company_name}")
        print(f"Manager name:{self.Manager_name}")
        print(f"Employee name:{self.Employee_name}")
        print(f"Team leader:{self.Leader_name}")

t=TeamLeader('Wipro pvt ltd','chetan patil','krushna patil','kartik patil')
t.show()

print("--------------------------------------------------------------")

#Ex-2 Hybrid inheritance
class Laptop:
    def __init__(self):
        self.name='hp'

class Keyboard(Laptop):
    def __init__(self):
        Laptop.__init__(self)
        self.k_type="Wirless"

class Mouse(Laptop):
    def __init__(self):
        Laptop.__init__(self)
        self.price=860

class Monitor(Keyboard,Mouse):
    def __init__(self):
        Keyboard.__init__(self)
        Mouse.__init__(self)
        self.company_name="samsung"

    def display(self):
        print(f"laptop name:{self.name}")
        print(f"keyboard type:{self.k_type}")
        print(f"Mouse price is:{self.price}")
        print(f"Monitor company name:{self.company_name}")

m=Monitor()
m.display()
        
        

        


