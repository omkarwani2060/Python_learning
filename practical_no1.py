print("hello Brother...!")

x = 10
print(type(x))

# input("enter the value:  " )


import datetime
x = datetime.datetime(2024, 2, 24, hour= 1, minute=12 ,second=59 )
print(x)




# write the current datetime code 

# Python program to illustrate Python get current time
# Importing datetime module
from datetime import datetime
# storing the current time in the variable
c = datetime.now()
# Displays Time
current_time = c.strftime('%H:%M:%S')
print('Current Time is:', current_time)
# Displays Date along with Time
print('Current Date and Time is:', c)


from datetime import datetime
c = datetime.now()
print("current date and time is: ", c)

# float value
c = 12.777
print(type(c))

a = False
print(type(a))

x ={"ram" : "value"}
print(type(x))

# time conversion 

# a = str(input("enter the values: "))
# print("a : ", a)
# print(type(a))

# operator 

a = 70
b = 30
c = a + b
print("addition : ",c )

x = 15
x = x + 15
print("x value : ",x)

h = 21
g = 54
l = g < h 
print("ans : ",l )

# a = 100
# b = 90
# c = a == b
# print("equal : ",c )

# a = 60
# b =90
# c = (a>20  and  b<10) or (a < 20)
# print(c)

# a = "omkar sadashiv wani"
# b = "omkar  wani"
# c = a is b 
# print("IS operator: ",c)


# a = ["omkar" , "mahesh "]
# b = ["omkar"]
# c = a not in b
# print("in operator : ",c )
# print("omkar" in a)


# conditions & statements 
 
x = 10
if (x == 10):
    print("x value is 10")


var = 70
if (var < 30):
    print("70 is biggest value ")
else:
    print("70 is smaller ")

# m = int(input("enter mark :"))
# if m >= 90:
#     print("a+ grade")
# elif m>= 70:
#     print("a grade")
# elif m>= 50:
#     print("b grade")
# else:
#     print("fail")


# # lmit car & bike 
# car = int(input("enter car speed : "))
# if car <= 80:
#     bike = int(input("enter bike speed : "))
#     if bike <= 40:
#         print("your are safe drive ")
#     else:
#         print("bike speed fast")
# else:
#     print(" fast car ")

# loop 

# sum = 0 
# n = int(input("N : "))
# while n > 0 :
#     sum = sum + n 
#     n = n-1
#     print("sum : ", sum)

# name = ("omkar wani")
# for i in name:
#     print(i)


# name1 = (range(4))
# for i in name1:
#     print(i)


# number = 1
# while number <=10:
#     print(number)
#     number = number + 1

# for i  in range(1,5):
#     for j in range(i):
#         print("*", end = " ")
# print()


# x = int(input("enter the value : "))
# if (x % 2 )  == 0:
#     print("even value")
# else:
#     print("odd value")


# num = int(input("enter value :  "))
# if num <=  100:
#     print("value is less than 100")
# else:
#      print("value is more than 100")


# mark = int(input("enter the mark :- "))
# if mark >= 70:
#     print("A grade")
# elif mark >= 65:
#     print("B+ grade")
# elif mark >= 60:
#     print("C grade")
# else:
#     print("FAIL")



# for i in range(11,1):
#     print(i)

# i = 11
# while (i>= 1):
#     print(i)
#     i-= 1

# for i in range(2):
#     for j in   range(3):
#         print(" * ",end=" ")
#     print("")


# i = 1
# while (i<=5):
#     j = 5
#     while(j>=i):
#         print(j,end=" ")
#         j-=1
#         i+=1
#         print( )



# i=1                        #line 1
# while(i<=5): 
#     print(i,end=' ')              #line 2
#     j=5                    #line 3
#     while(j<=1):           #line 4
#         print(j, end=' ')  #line 5
#         j-=1               #line 6
#         i-=1                   #line 7
#     print()                #line 8


# for i in range(5):
#     for j in range(i):
#         print(i,end=" ")
#         # j-=1
#     print( )


# for letter in "PYTHON":
#     if letter == "O":
#         break
#     print("current string: ",letter)


# for letter in "OMKAR":
#     if letter == "M":
#         # continue
#         pass
#     print("statement: ",letter)

    # print('hello world ')

# a = """omkaykjm
# jkjdakjkajkjljl kkkakk
# kakkakkakakka
# akkakakka"""
# print(a)


# a = ("hello world")
# print(a)
# print("update string:",a[:6]+"python")
# print(a[1])
# print(a[0:10])
# print(a[:3])
# print(a[-2])



# a = "hello broTher aNd sistER"
# x =a.casefold()
# print(x)
# s =x
# s = x.center(100)
# print(s)
# print(s.count("e"))
# str1 = "ok boss"
# str2 = "ok bosses"
# result = str1 ==str2
# print(result)


