# basic python syntax
print("hello python!..")
print(f"Jay Shree Ram")

print("my name is omkar.","my age is 20")

print(20)
print(20+20+10)
print(20*20)
print(10/2)
print(20**2)
print(20-10)

# variables = value

name = "omkar"     # variable = name        value = omkar
print(name) 

age = 20           # variable = age         value = 20
print(age)

price =203.80      # variable = price       value = 203.80
print(price)

square = 4*25      # variable = square      value = 4*25
print("square value is :",square)


# assign value
new_age = age       
print("new age is:",new_age)


# data type

name = "omkar"      # string datatype
print(type(name))

age = 20            # int datatype
print(type(age))

price =25.99        # float datatype
print(type(price))

ans = True          # boolean datatype
print(type(ans))

empty = None        # none datatype
print(type(empty))


# string datatype write in 3 method 
name1 = "omkar"
name2 = 'omkar'
name3 = '''omkar''' 
print(name1)
print(name2)
print(name3)


# print Sum

a = 10
b = 100
sum = a+b
print("sum:",sum)


# single line Comment
""" multiple
 line 
 Comment """ 


# types of operator

# arithmetic operator

a = 10
b = 2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a**b)

# relational operator

a = 10
b = 20
print(a==b)
print(a!=b)
print(a<b)
print(a>b)
print(a<=b)
print(a>=b)

# assignment operator

a = 10
b=a         # 10 =10
print(b)

a +=1       # 10+1
print(a)

a-=10       #11-10
print(a)

a *= 10     #1*10
print(a)

a /= 2      # 10/2
print(a)

b %= 3      # 10%3 = 1
print(b)

a **=2
print(a)       #5**2 = /25


# logical operator

#NOT operator
a = 10
b = 20
print(not (a<b))        # not (10<20) = false       (10<20)= true

val1 = True
val2 = False
print(not val2)

# AND operator

a = 10
b = 20
print((a==b) and (a<b))      # (10 == 20) and (10<20) = False
print((a!=b) and (a<b))      # (10!= 20) and (10<20) = True

# OR operator

a = 10
b = 20
print((a==b) or (a>b))      #(10==20) or (10>20) = false  (false or false) = false
print((a!= b) or (a>b))     # (10!= 20) or (10>20)= TRue  (true or false) = true

val1 = True
val2 = False
print((val1==val2) or(val2!= val1))    # (false or true) = true


# type conversion

# automatically compiler convert
a = 10
b = 9.50
print("c: ",a+b)       # compiler convert the int to float

#casting 

a = "20"
b = 10
print(type(a))
print(int(a)+b)     # a type casting on int datatype
b = int(a)
print(type(b))


# input value

# a = input("Enter your name:")
# print("welcame ",a)

# age = int(input("enter age:"))      # int value input
# print("age:",age)

# num = float(input("enter best number:"))
# print("best number:",num)

name = input("enter your name:")
age = int(input("enter age:"))
marks = float(input("enter marks float value:"))
print("welcome",name)
print("age:",age)
print("your math marks:",marks)


# practice Question

# 1
num1 = int(input("enter number 1:"))
num2 = int(input("enter number 2:"))
sum = num1 + num2
print("sum:",sum)

# 2
a = int(input("enter the room side length:"))
area = a*a
print("square area:",area)

# 3
num1 = float(input("Enter number:"))
num2 = float(input("enter number:"))
avg =( num1 + num2 )/2
print("average:",avg) 

# 4
a = int(input("enter number:"))
b = int(input("enter number:"))
print("ANS:",a>=b)

# 5
a = (2**2 *4 -3 +1 )/4
print(a) 
