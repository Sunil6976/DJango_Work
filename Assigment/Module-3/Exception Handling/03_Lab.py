# Write a Python program to handle file exceptions and use the finally block for closing the file.
try:
    f=open("akash.txt",'r')
    f.write('welcome to krushna patil...')
    f.close()
except Exception as e:
    print(e)
finally:
    print("end of the code")


