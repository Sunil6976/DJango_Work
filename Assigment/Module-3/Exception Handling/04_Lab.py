# Write a Python program to print custom exceptions.
class NotEligibleError(Exception):
    pass
try:
    age=int(input("Enter the age of person:"))
    if age<18:
        raise NotEligibleError("Person not eligible for vote")
    else:
        print("Person are eligible for Vote...")
except NotEligibleError as e:
    print(e)
except ValueError:
    print("please enter a valid age to person...")
finally:
    print("code is end of the block")
