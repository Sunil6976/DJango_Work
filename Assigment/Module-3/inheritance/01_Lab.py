#Write Python programs to demonstrate different types of inheritance (single, multiple, multilevel, etc.).
#1.single inheritance
class Pen:
    def __init__(self):
        self.name="Styllo"
        self.price=8
        self.Inc_color="Blue"

class NotBook(Pen):
    def __init__(self):
        super().__init__()
        self.NotBook_Size='A4_Size'
    def show(self):
        print(f"pen:{self.name}")
        print(f"price:{self.price}")
        print(f"Inc_color:{self.Inc_color}")
        print(f"Not book size:{self.NotBook_Size}")

n=NotBook()
n.show()

print("----------------------------Multiple inheritance------------------------------")

#Multiple inheritance
class Principle:
    def __init__(self):
        super().__init__()
        self.name="Nitin"
        self.subject="DBMS"

class Teacher:
    def __init__(self):
        super().__init__() 
        self.Department="BCA"
        self.Stu_Population=75

class Student(Principle,Teacher):
    def __init__(self):
        super().__init__()
        self.Stu_class="MCA-II"
        # Principle.__init__(self)
        # Teacher.__init__(self)

    def display(self):
        print(f"Principle name is:{self.name}")
        print(f"Teaching subject:{self.subject}")
        print(f"Teacher Department:{self.Department}")
        print(f"Student populations:{self.Stu_Population}")
        print(f"Student class:{self.Stu_class}")

s=Student()
s.display()

print("-----------------------------Multilevel inheritance------------------------------")

#Multilevel inheritance
class Laptop:
    def __init__(self):
        self.company='hp'
        self.ram='16GB'
        self.color='Black'

class keyboard(Laptop):
    def __init__(self):
        super().__init__()
        self.type="wirless"
        self.price=800

class Mouse(keyboard):
    def __init__(self):
        super().__init__()
        self.m_Company="hp"
        self.M_color='silver'

    def result(self):
        print(f"laptop company:{self.company}")
        print(f"Ram:{self.ram}")
        print(f"Laptop color:{self.color}")
        print(f"keyboard type:{self.type}")
        print(f"keyBoard price:{self.price}")
        print(f"Mouse company:{self.company}")
        print(f"Mouse color:{self.M_color}")

r=Mouse()
r.result()

       