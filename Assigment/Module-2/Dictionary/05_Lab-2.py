# Write a Python program to count how many times each character appears in a string.
str="swapnil patil" 
count={}
for char in str:
    if char in count:
        count[char]+=1
    else:
        count[char]=1
print(count)
