# Write a Python program to write multiple strings into a file. 
with open('demo.txt','w')as f:
    f.writelines('python is popular programming language! ' \
    'Python is platform independent programming languagge! ' \
    'python is an object oriented programming language! ' \
    'python is interpreted programming language!')
    
print("File successfully write here...")

