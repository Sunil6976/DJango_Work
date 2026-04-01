# Q.Practical Example 7: Write a Python program to calculate grades based on percentage using if-else ladder. 

marks=int(input("Enter the marks:"))
if marks<1000 and marks>=80:
    print("A Grade")
elif marks<80 and marks>=70:
    print("B Grade")
elif marks<70 and marks>=65:
    print("C Grade")
elif marks<65 and marks>=55:
    print("D Grade")
elif marks<55 and marks>=40:
    print("Pass")
else:
    print("Fail")
    