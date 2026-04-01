#Write a Python program to demonstrate the use of local and global variables in a class.
name='swapnil'
class Student:
    def __init__(self,rollno,Branch):
        self.rollno=rollno
        self.Branch=Branch

    def display(self):
        print(f"Student name is:{name}")
        print(f"Student rollno is:{self.rollno}")
        print(f"Student Branch is:{self.Branch}")

s=Student(41,"MCA")
s.display()

