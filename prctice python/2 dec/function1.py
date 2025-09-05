# basic function

# def amit():
#     print("Amit Sunil Wayfal")
# amit()


# quection 1

# def amit(name,roll):
#     print("my name is ",name)
#     print("Roll no:- ", roll)
# amit("mahesh",1019_1)

# question 2        addition program

# def sum():
#     print("hello Addition")
#     a = int(input("Enter no: "))
#     b = int(input("Enter no: "))
#     c = int(input("Enter no: "))
#     sum1 = a+b+c
#     print(sum1)
# sum()
# sum()
# sum()

# quection 3

# def fun1(name,surname):
#     print("Hello sir,\n",name,surname)
#     return "thank you!.."
# a = fun1("omkar","wani")
# print(a)


# question 4

# def sub(name,no="98"):
#     print(f"Subject name: {name}")
#     print(f"marks is: {no}")

# sub("math",90)
# sub("science")      # default paramiter

# reccurssion function

# n = int(input("Enter Number:"))
# def fun1(n):
#     if n ==1 or n ==0:
#         return 1
#     return n* fun1(n-1)
# print(f"the Number factorial is {fun1(n)}.")

#quection 6

# Function to calculate the factorial of a number

# def factorial(n):
#     if n < 0:
#         return "Factorial is not defined for negative numbers"
#     elif n == 0 or n == 1:
#         return 1
#     else:
#         result = 1
#         for i in range(2, n + 1):
#             result *= i
#         return result
# number = 7
# print(f"The factorial of {number} is {factorial(number)}")



# quection 7  check if a number is prime or not prime

# def prime(n):
#     if n<=1:
#         return False
#     for i in range(2, int(n**0.5)+1):
#         if n%i ==0:
#             return False
#     return True
# number = 19
# print(f"is {number} is prime Number? {prime(number)}")

# quection 8    sum of the list 

# def sum(n):
#     total = 0
#     for num in n:
#         total +=num
#     return total
# number = [1,2,3,4,5,6]
# print(f"The sum of the List is {sum(number)}")

# quection 9

# def reverse(s):
#     return  s[::-1]
# string = "Good Morning"
# print(f"this reverse string is {reverse(string)}")


# smallest number of 3 number

# def fun1(a,b,c):
#     if (a<b and a<c):
#         return a
#     elif (b<a and b<c):
#         return b
#     elif (c<a and c<b):
#         return c
# a = 90
# b = 150
# c=64
# print(fun1(a,b,c))


# quection 10

# import math
# print(math.factorial(6))        # short of factorial 

# quection 11


# num = (1,2,3,4)
# def fun1(num):
#     if num==1:
#         return 1
#     return num*fun1(num-1)
# print(f"factorial: {fun1(num)}")



import math
print(math.factorial(2+3+1))  # add the number and two number between in addition sign



