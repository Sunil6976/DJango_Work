#Write a Python program to merge two lists into one dictionary using a loop. 
l1=["name","password","email"]
l2=["Swapnil","swapnil#1234s","swapnil@gmail.com"]

dct={}
for i in range(len(l1)):
    dct[l1[i]]=l2[i]
print(dct)




