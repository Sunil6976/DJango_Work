# x='suniel'
# def myfunc():
#     print(x + 'is hero')

# myfunc()
# import random


# x='aniel'
# def myfunc():
#     x='suniel'
#     print(x+ 'is hero')

# myfunc()
# print(x+ 'is hero')


# x=range(5)
# print(x)


# print(random.random())
# print(random.randint(1,3))
# print(random.randrange(1,2,10))

from functools import reduce


a='sunil suthar'
print(len(a))

b='suniel suthar is a geniuos'
if'a' in b:
    print('yes')


c='hello, suniel'
print(c[2:8])


#first
d='sunil suthar'
print(d[:9])

#end
e='my name is aniel'
print(e[4:])


f='pragya gehlot'
print(f[-5:-3])



#methoda
z=' Hello, world'
print(z.lower())
print(z.upper())
print(z.strip()) #white space htata h
print(z.replace('e','a'))
print(z.split())
print(z.center(4))
print(z.count('j'))
print(z.encode())
print(z.endswith('a'))
print(z.find('o'))   #show negative but not error 
print(z.index('H'))    #show errror
print(z.rfind('o'))
print(z.rstrip())
print(z.swapcase())
print(z.title())
print(z.zfill(15))



# print(3**3)

# print(12//5)

# x=5
# y=5
# print(x is y)

# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x

# print(x is z)
# print(x is y)
# print(x == y)

# x = [1, 2, 3]
# y = [1, 2, 3]

# print(x == y)
# print(x is y)

fruits = ["apple", "banana", "cherry"]
print('banana' in fruits)
print('banana' not in fruits)
print('date' in fruits)
print('data' not in fruits)


print(6 & 3)
print(6 | 3)
print(6 ^ 3)



i = 1

while i <= 5:
    print(i)
    i += 1

def my_function(name = "friend"):
  print("Hello", name)

my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")

def decorfunc(myfunc):
    def wrapper():
        print('before')
        myfunc()
        print('after')

    return wrapper

@decorfunc
def myfunc():
   print('hello')

myfunc()


def simple_gen():
  yield "Emil"
  yield "Tobias"
  yield "Linus"

gen = simple_gen()
print(next(gen))
print(next(gen))
print(next(gen))



x=lambda a:a+10
print(x(4))


#map----list ke sabhi element pr operation perform krna ho  to
number=[9,8,7,3]
result=list(map(lambda x:x*2,number))
print(result)

#filter---condition true ho tbahi un pr opration perform ho
num=[8,7,11,23,40]
result=list(filter(lambda x:x%2==0,num))
print(result)



#reduce--ek single value return krega
num=[4,5,7,8]
result=reduce(lambda x,y:x*y,num)
print(result)

def countdown(n):
  if n <= 0:
    print("Done!")
  else:
    print(n)
    countdown(n - 1)

countdown(5)


thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)


car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.items()

print(x) #bef

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x=thisdict.update({'year':2020})
print(x)


num = [1,2,3,4,5]
sum = list(map(lambda  x:x*2,num))
print(sum)

num = [1,2,3,4,5,6]
sum = list(filter(lambda x: x%2==0,num))
print(sum)

num = [5,6,7,8,9]
sum = reduce(lambda x, y: x + y, num)
print(sum)

