# function argument

# def fun1(name,age):
#     print("good morning,", name)
#     print("your age: ",age)
# fun1("balya",19)

# return keyword

# def fun1(name,surname):
#     print("hello sir, ",name,surname)
#     return "Thank you!"               # return keyword
   
# a = fun1("omkar","wani")
# print(a)

# default parameter

def man(name,roll="20"):
    print(f"Good Morning",{name})
    print("Roll No:",roll)
man("omkar",17)
man("mahesh")       # default parameter enter   

# reccursion function

# factorial(n):- n* factorial(n-1) 

# n = int(input("enter number: "))
# def fun1(n):
#     if n ==1 or n ==0:
#         return 1
#     return n * fun1(n-1)
# print(f"this number factorial is {fun1(n)}")