#Grade management system

marks=int(input("Enter the marks:"))
def student():
    if marks>88 and marks<=100:
        print("A Grade")

    elif marks>78 and marks<=88:
        print("B Grade")

    elif marks>68 and marks<=78:
        print("C Grade")

    elif marks>55 and marks<=68:
        print("C+ Grade")

    elif marks>50 and marks<=55:
        print("D Grade")

    elif marks>40 and marks<=50:
        print("Pass")
    else:
        print("Fail")

student()
