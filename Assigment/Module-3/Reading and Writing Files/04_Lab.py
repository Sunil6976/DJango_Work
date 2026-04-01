# Write a Python program to check the current position of the file cursor using tell(). 
with open('demo.txt','r')as f:
    print("The file current cursor present is",f.tell())
    data=f.read()
    print(data)

