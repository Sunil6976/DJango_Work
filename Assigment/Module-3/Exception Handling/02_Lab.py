# Write a Python program to demonstrate handling multiple exceptions. 

#index out of exceptions
try:
    l=[10,20,30,40,50]
    print(l[5])
except Exception as e:
    print(e)
else:
    print("code is always executed...")
finally:
    print("code is end of to the block")

print("------------------------------------------")

#type exception
try:
    a="swapnil"
    b=10
    print(a+b)
except Exception as e:
    print(e)
else:
    print("code is always executed...")
finally:
    print("Finally block is end of the code")

print("--------------------------------------")

#key exceptions error
try:
    dct={"name":"krushna","email":"krushna@gmail.com","id":105}
    print(dct["rollno"])
except Exception as e:
    print("key error:",e)
finally:
    print("end of the code...")

print("-------------------------------------")

#File exceptions error
try:
    with open('python.txt','r')as f:
        data=f.read()
        print(data)
except Exception as e:
    print(e)
finally:
    print("end of the code...")

print('---------------------------------------')

#name Exceptions error
try:
    print(names)
except Exception as e:
    print(e)
finally:
    print("end of the code..")

print("---------------------------------------")

#name error
try:
    a='patil'
    b=int(a)
    print(b)
except Exception as e:
    print(e)
finally:
    print("End of the code")





