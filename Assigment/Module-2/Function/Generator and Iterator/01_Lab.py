#Write a generator function that generates the first 10 even numbers. 
def even_number():
    n=2
    i=0
    while i<10:
        yield n
        n+=2
        i+=1

for num in even_number():
    print(num)
