#Q.Practical Example 8: Write a Python program to check if a person is eligible to donate blood using a nested if.

age=int(input("Enter the age of person:"))
weight=float(input("Enter the weight of person:"))
if age>=18:
    if weight>=50:
        print("you are eligible donate blood")
    else:
        print("you are not eligible: weight want must be 50kg")
else:
    print("you are not eligible : age want must be 18 year")
    
