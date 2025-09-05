# print("hello python")

# def fun():
#     print("hello")
# fun()
# fun()

#sqaure of the number 
# def square(a):  
#     k = a**2
#     print(f"{a} square of {k}")
# square(21)

# create a function take two numbers as parameter return thise sum.
# def sum(a,b):
#     sum = a+b
#     return sum
#  # print(sum(8,2))
# sum1 = sum(8,10)
# print(sum1)

# write a function multiply that multilies two number ,but can also accept and accept string.
# def multiply(val1,val2):
#     return val1 * val2
# print(multiply(8,10))
# print(multiply('a',5))
# print(multiply(5,"a"))

# that return a both a area and circumference of circle given of radius.
# def circle(radius):
#     area = 2*(22/7)*radius* radius
#     circumference = 2* 3.14 * radius
#     return area,circumference
# a,c = circle(3)
# print("area:",a,"\n","ciecumference:",c)

#that greets a user.if not name is provied,it should greets with a default name.
# def name(a= " Omkar Dada"):     # default parameter
#     return "hello," + a + " !"
# print(name("Gotya Don"))
# print(name())                       # DEFAULTE 

# Lambda function to compute the cube of a number.
# cube = lambda x: x ** 3
# print(cube(5))              # lambda function

# def cube(val):
#     return val ** 3
# a = cube(5)
# print(f"5 cube is {a} ")

# takes variable number of arguments and return their sum. function *args

# def sum_all(*args):
#     return sum(args)
# print(sum_all(1,2,3,4,5,6,7,8,9))

# sum = 0                                     # for loops ans 
# for i in range(1,11):
#     sum += i
# print(sum)

# function **kwargs. create a accepts any number of keyword args and print format key:value.
 
# def all_value(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key} : {value}")
# all_value(name = "shaktiman", style = "viman")
# all_value(name = "spiderman", work = "spider throw" )
# all_value(name = "ironman", age = 30, dress = "Ironstyle")

# generate the function with yield.
#  write a function with yield that yeild even number up to a specified limit.

# def even_all(limit):
#     for i in range(2,limit+1,2):
#         yield i 
# for num in even_all(20):
#     print(num)

# def even(limit):                    # 1 to 10 even
#     for i in range(0,limit+1, 2):
#         yield i
# for num in even(10):
#     print(num)

# recurssive functin : calculate the factorial of number

def fact(num):
    if num == 1:
        return 1
    return num * fact(num -1)
print(fact(5))