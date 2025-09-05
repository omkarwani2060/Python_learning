# w = ["omkar","mahesh","jagadeesh","karan","amit"] 
# for i in w:
#     print(i)

#     for i in range(1,6):
#         for j in range(i):
#             print("*",end =" ")
#         print( )

# for l in "i am omkar":
#     if l =="o":
#         break
#     print("current l: ",l )

    # string 

print("hello  friend ")

# a = """jan 
#         feb
#         march 
#         april
#         may
#         june"""
# print(a)

# a = "hello friend"
# x = a.capitalize()
# print(x)

# b = "all letter are center..!"
# c = b.center(50)
# print(c)

# l1 = ["omkar","mahesh","karan","babu","ashok"]
# print(l1)

# l1 = list(("dog","cat","man","woman","land"))
# print(l1)

# l1 = [1,2,3,4,5,6,7,8,9]
# print(l1[1:9])

# l2 = ["pune","nagar"]
# l2[0:2]=["amaravati","mumbai"]
# print(l2)

# l1 = ["nagar","supa","shirur","karegoan","bhima"]
# l1.insert(2,"kamgoan")
# print(l1)
# l2 = ["alandi","BJS"]
# l1.extend(l2)
# print(l1)

# l1.remove(2)
# l1.pop()
# del l1[2]
# print(l1)
# l1.clear()
# print(l1)

# tuple

# t1 = ("land","mand","cand","kand")
# print("size: ",len(t1))

# om = ("tiger","lion","rat","python")
# print(om)
# omkar = list(om)
# print(omkar)
# omkar[3] = "rabbit"
# print(omkar)
# om = tuple (omkar)
# print(om)

# f = ("banana","apple","potapo","graphs","fruit")
# for i in f:
#     print(i)

# k1 = (1,2,3,4,5,6)
# k2 = (1,2,3,4,5)
# print(k1 == k2)
# print(k1 > k2)

# dictionary

# d1 = {1:"omkar", 2:"mahesh" , 3:"amit" ,4:"balya" }
# z = d1.items()
# print(z)

# d1 = {1:"omkar",2:"mahesh",3:"karan"}
# d1[3] = "jagadeesh"
# print(d1)
# del d1[2]
# k = d1.keys()
# print(k)

# def function1():
#     print("hello dosta ")
# function1()

# def ff1(a,b):
#     print("1: ",a)
#     print("2: ",b)
# # ff1("one","two")

# def ll1(son1,son2,son3):
#     print("my first son : ",son2)
# ll1("mahesh","amit","jagadeesh")

# def apps(app):
#     for i in (app):
#         print(i)
# a = ["facebook","insta","whatsapp","snapchat"]
# apps(a)

# x = lambda a : 10 + a
# print(x(24))

# def function1(x):
#     return x * 10
# print(function1(5))
# print(function1(10))

# def fact(x):
#     if x == 1:
#         return 1
#     else:
#         return(x + fact(x-1))
# num = int(input("num = "))
# print("the factorial ",num , "is ",fact(num))

# x = lambda a: a * 10
# print(x(10))

# z = 25 
# def my():
#     global z
#     print(z * 10 )
# my()

# from random import choice 
# l1 = [1,2,3,4,5,6,7]
# print(choice(l1))

# from random import randint
# otp = randint(1000,9999)
# print("your otp: ",otp)

# from random import shuffle
# l2 = ["omkar","amit","mahesh","karan","jagadeesh"]
# shuffle(l2)
# print(l2)

# import math 
# print(math.ceil(5.1))


# om = "omkar sadashiv wani "
# file = open("demo2.txt","a")
# file.write(om)
# print("successfilly ")
# file.close()

# try:
#     a = int(input("enter value: "))
#     b = int (input("enter value: "))
#     c = a/b
#     print("ans: ",c)
# except Exception as c:
#     print(c)

# class may():
#     r = ((10*10)+10)-100
# m1 = may()
# print(m1.r)


# class myclass:
#     def __init__(self):
#         print("my name  is omkar wani...!")
# m1 = myclass()



# class myclass:
#     def __init__(self,name,no):
#         self.name = name
#         self.no = no
#     def function(self):
#         print("my name is " + self.name)
# m = myclass("omkar" , 1023)
# m.name
# m.no
# print("number: ",m.no)
# print("name: ",m.name)

# # single inheritance 
# class parentclass:
#     def function1(self):
#         print("parent class called")
# class childclass(parentclass):
#     def function2(self):
#         print("child class called ")
# c1 = childclass()
# c1.function1()

# multilevel inheritance

# class one:
#     def function1(self):
#         print("parent class ")
# class two(one):
#     def function2(self):
#         print("child class ")
# class three(two):
#     def function3(self):
#         print("last child class")
# c1 = three()
# c1.function3()

#hybrid 
# class f1:
#     def function1(self):
#         print("f1 is print ")
# class f2(f1):
#     def function2(self):
#         print("f2 is child class ")
# class f3(f1):
#     def function3(self):
#         print("f3 is child class")
# class f4(f2,f3):
#     def function4(self):
#         print("f4 is child class ")
# call = f4()
# call.function1()
# call.function3()

#overriding method 
# class h1:
#     def function(self,a):
#         print("class h1")
# class h2(h1):
#     def function(self,a):
#         print("class h2")
#         super().function(10)
# class h3(h2):
#     def function(self,a):
#         print("class h3")
#         super().function(10)
# m = h3()
# m.function(1)

# abstraction 
# class animals:
#     def milk(self):
#         pass
# class cow(animals):
#     def milk(self):
#         print("cow milk is' 40rs liter")
# class bafello(animals):
#     def milk(self):
#         print("bafello milk is 70rs liter")
# COW = cow()
# BAFELLO = bafello()
# COW.milk()
# BAFELLO.milk()

# class A:
#     def __init__(self,a) -> None:
#         self.__a = a
#     def show(self):
#         print("protected value: ",self.__a)
# class B(A):
#     def __init__(self,b) -> None:
#         super().__init__(b)
#     def showB(self):
#         print(self.__a)
# obj = A(40)
# obj.show()

# regular expression

# import re 
# pattern = r"^12345"
# string = "12345678"
# x = re.match(pattern,string)
# print(x)

# import re 
# txt = "my name is omkar sadashiv wani..! "
# x = re.search("wani",txt)
# print(x)

# import re
# str1 = " Dikshita Is Baby Girl"
# print("before replace: ",str1)
# result = re.sub(r"[a-z]","0",str1)
# print("after replace: ",result)

