def sum (a ,b):                                         # function definition
    sum = a+b
    print(sum)
sum(10,20)                                              # function call
sum(20,90)
sum(100,100)

def sum(a,b):                                            # using return keyword 
    return a+b
sum = sum(10,5)
print(sum)

def hello():                                            
    print("Ram Krushna Hari")
hello()
hello()

output = hello()                        # none value print  not use parameter
print(output)                                           

def fun(a,b,c):                                        # average of three number
    avg = (a+b+c)/3
    print(avg)
fun(10,5,5)

def mul(a,b=10):                                        # default parameter
    print(a*b)
mul(6)

def mul (a=10,b=8):
    print(a*b)
mul(10,10)

#1              WAF to print the length of a list.
name = ["omkar","ganesh","vijay","ajay","vir","mahesh","sunil","dilip",'ashok']
print(len(name))

def names(list):
    print(len(list))
names(name)
#2              WAF to print the element of a list in a single line.
heroes = ["omkar","ganesh","vijay","ajay","vir","mahesh","sunil","dilip",'ashok']
def li(list):
    for i in list:
        print(i,end=" ")  
li(heroes)
#3                     WAF to find the factorial of n.
def fact(n):
    fact= 1
    for i in range(1,n+1):
        fact*=i
    print(fact)
fact(6)
#4                                       WAF to convert USD to INR.
def converter(USD_val):
    INR_val= USD_val*83
    print(USD_val,"$ =",INR_val,"INR")
converter(830)
#5                              WAF to even and odd print
def input(num):
    if (num%2==0):
        print("odd number:",num)
    else:
        print("even number:",num)
input(10)
input(17)
   