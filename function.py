# in-built function

#print() , range(), round(), len(), max(), min()


# user define function 

# create function 
def function1():
    print("hello broyther")
    print("good morning")
# calling function 
function1()

# function with one arguments

def function1(a):
    print("A : ",a)
# calling function
function1(10)

# function with multiple arguments
def myfunction(a,b):
    print("A: ",a)
    print("B: ",b)
myfunction(10,20)

# keywords arguments

def myfunction(son1,son2,son3):
    print("youngest son is:",son2)
myfunction(son1="mahesh",son2="amit",son3="karan")


# defoult parameter value

def myfunction(state="maharashtra"):
    print("i am from: ",state)
myfunction("gujarat")
myfunction("keral")
myfunction("goa")
myfunction("rajastan")
myfunction()      # this value on default  parameter in


# passing list into function 
def myfunction(fruit):
    for i in fruit:
        print(i)
f = ["apple","banana","kiwi","mongo"]
myfunction(f)                    


# return values from function
def myfunction(x):
    return 10*x
print(myfunction(5))
print(myfunction(6))
print(myfunction(7))


# rcursion function 
def factorial(x):
    if x == 1:
        return 1
    else:
        # calling recursion function
        return (x*factorial(x-1))
num = int(input("num:  "))
print("the factorial is",num, "is : ",factorial(num))


# anonymous function (lambda function)

x = lambda a : a+10
print(x(5))

# multiple argument in lambda function
y = lambda a,b:a*b
print(y(5,10))


# global variable 
z = 26
def myfunction():
    global z
    print("Z: ",z)
myfunction()

p =12
def myfunction():
    global  p
    print("p :",p)
    p = 20
myfunction()
print("second p: ",p)


# local variable 

def sum(x,y):
    sum = x+y
    return sum
print(sum(5,10))
print(x)  # variable x is a local variable 

