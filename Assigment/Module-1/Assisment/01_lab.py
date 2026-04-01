#Simple calculator program by using the if else and el-if and and function using
choice=input("Enter Your choice(+,-,*,/):")

def calculator():
    n1=int(input("Enter the number one:"))
    n2=int(input("Enter the number two:"))

    if choice=='+':
        print(f"Addition of {n1} and {n2} is:",n1+n2)

    elif choice=='-':
        print(f"Substraction of {n1} and {n2} is:",n1-n2)

    elif choice=='*':
        print(f"Multiplication of {n1} and {n2} is:",n1*n2)

    elif choice=="/":
        print(f"Division of {n1} and {n2} is:",n1/n2)

    else:
        print("You are the Wrong choice...")

calculator()
