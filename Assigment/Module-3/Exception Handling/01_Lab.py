#Write a Python program to handle exceptions in a simple calculator (division by zero, invalid input).
try:

    num1=int(input("Enter the num1:"))
    num2=int(input("Enter the num2:"))

    result=num1/num2

    print(f"The Division of {num1} and {num2} is:",result)
except Exception as e:
    print(e)
else:
    print("everything is okk..")
finally:
    print("Finally block is always executed..")





    