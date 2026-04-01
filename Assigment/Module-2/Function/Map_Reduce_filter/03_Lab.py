#Write a Python program that filters out even numbers using the filter() function. 
lst=[12,17,44,66,71,77,90,33]
even=filter(lambda x:x%2==0,lst)
print(list(even))
