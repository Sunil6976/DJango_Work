#Write a Python program to show method overriding.
class Rohit:
    def __init__(self,age,Qualification,address):
        self.age=age
        self.Qualification=Qualification
        self.address=address

    def show(self):
        print(f"Rohit age is:{self.age}")
        print(f"Rohit Qualification:{self.Qualification}")
        print(f"Rohit Address:{self.address}")

class Vishal(Rohit):
    def __init__(self,age,Qualification,address):
        self.age=age
        self.Qualification=Qualification
        self.address=address

    def show(self):
        print(f"Vishal age is:{self.age}")
        print(f"Vishla Qualification:{self.Qualification}")
        print(f"Vishal Address is:{self.address}")

r=Rohit(20,"BCA-III","jalgaon")
r.show()

v=Vishal("21","BCA","parola")
v.show()
