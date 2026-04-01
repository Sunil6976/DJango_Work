#Write a Python program to write multiple strings into a file. 
with open('demo.txt','w') as f:
    f.writelines("Python is platform independent program language!" \
    "Python is High level programming langauge!" \
    "Python is object oriented programming language!" \
    "Python is portable!" \
    "Rich library support")
    f.close()
    print("Multiple line successfully write in file...")
    