#Write a Python program to show method overloading.
from multipledispatch import dispatch

class calculator:

    @dispatch(int,int)
    def add(self,a,b):
        print(a+b)

    @dispatch(int,int,int)
    def add(self,a,b,c):
        print(a+b+c)

c=calculator()
c.add(10,20)
c.add(10,20,30)






