#Write a Python program to create a calculator using functions. 

choice=input("Enter your choice(+,-,*,/):")
def calculator(choice):
    num1=int(input("Enter the number one:"))
    num2=int(input("Enter the number two:"))

    if choice=='+':
        print(f"Addition of {num1} and {num2} is:",num1+num2)

    elif choice=='-':
        print(f"Substraction of {num1} and {num2} is:",num1-num2)

    elif choice=='*':
        print(f"Multiplication of {num1} and {num2} is:",num1*num2)

    elif choice=='/':
        print(f"Division of {num1} and {num2} is:",num1/num2)

    else:
        print("you are Wrong choose opetion")

calculator(choice)
    
