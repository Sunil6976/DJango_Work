#Write a Python program to apply the map() function to square a list of numbers. 
l=[1,2,3,4,5,6,7,8,9,10]
square=map(lambda x:x*x,l)
print(list(square))
