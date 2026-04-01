#Write a Python program to check the current position of the file cursor using tell().
with open('demo.txt','r')as f:
    print("Starting positions cursor:",f.tell())
    data=f.read(10)
    print(data)
    print("Ending positions of cursor:",f.tell())

