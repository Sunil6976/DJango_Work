# Q.Practical Example 6: Write a Python program to check if a number is prime using if_else. 
num=int(input("Enter the number:"))
if num<2:
    print("is not prime number",num)
else:
    is_prime=True
    for i in range(2,num):
        if num%i==0:
            is_prime=False
            break
    if is_prime:
         print(num,"Number is prime")
    else:
         print(num,"number is not prime")






