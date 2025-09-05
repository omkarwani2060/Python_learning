                                                    #del keyword 
# class student:
#     def __init__(self,name):
#         self.name = name
# s1 = student("omkar")
# print(s1.name)
# del s1.name            # delete object 
# print(s1.name)

                                                         # private attribute & methods
# class bank:
#     def __init__(self,ac_no,pas):
#         self.accno = ac_no          
#         self.__pas = pas        # write the __ on before the attribute & methods
#     def see(self):
#         print(self.accno)
#         print(self.__pas)
# b1 = bank(12345,"omkar")
# print(b1.accno)
# # print(b1.__pas)              # do not print pas value that error 
# b1.see()


# class one:
#     __name = "anonymous"        # class within vlue they access
#     print(__name)
# one()   


# class two:
#     def __hide(self):
#         print("I am hide in two number box..")
#     def not_hide(self):
#         self.__hide()          # __ symbol => (private)
# t2 = two()
# t2.not_hide()                  # they are print 
# t2.__hide()                    # they are not print

                                                                    #inheritance
# class car:
#     colour = "Black" 
#     @staticmethod
#     def start():
#         print("car started..")
#     @staticmethod
#     def stop():
#         print("car stop...")
# class toyotacar(car):
#     def __init__(self,name):
#         self.name = name
# car1 = toyotacar("forchuner")
# car2 = toyotacar("mastage")
# print(car1.name)
# print(car2.colour)

                                                                # single inheritance
# class A:                                      #1
#     @staticmethod
#     def hello():
#         print("class A . Hello!")
#     @staticmethod
#     def bye():
#         print("class B .. BYE!")    
# class B(A):
#     def __init__(self,name):
#         self.name = name
#         print("Class",self.name)
# cls = B("omkar")
# cls.name
# cls.bye()
# cls.hello()
                                                            #2
# class college():
#     @staticmethod
#     def bacholer():
#         print("I learn on language :- python,java")
# class college1(college):
#     def __init__(self,lang):
#         self.lang = lang
# c =  college1("javascript")
# print(c.bacholer())
# print(c.lang)
                                                            # MULTI-LEVEL INHERITENCE
# class worker:
#     @staticmethod
#     def low():
#         print("worker are the lowest class.")
# class superviser(worker):
#     def __init__(self,position):
#         self.position = position
# class HR(superviser):
#     def __init__(self,position1):
#         self.position1 = position1
# h1 = superviser("middle class..")
# h1 = HR("higher class..")
# print(h1.low())
# print(h1.position1)
# print(h1.position)
                                                    #2
# class h1:
#     @staticmethod
#     def first():
#         print("low class")
# class h2(h1):
#     cls = "middle class"
# class h3(h2):
#     def __init__(self,name):
#         self.name = name
# h = h3("high class")
# print(h.first())
                                                         # multiple inheritance
# class A:
#     value1 = "class A is student smart"
# class B:
#     value2 = "class B is student very smart"
# class C(A,B):
#     value3 = "class C student very very smart"
# student = C()
# print(student.value1)
# print(student.value2)
# print(student.value3)
                                                               # super() method
# class car:
#     def __init__(self,type):
#         self.type= type
#     @staticmethod
#     def start():
#         print("car is started..")
# class honda(car):
#     def __init__(self, name,type):
#         self.name = name
#         super().__init__(type)
#         super().start()       
# car1 = honda("aura","diseal")
# print(car1.type)
# print(car1.name)
                                                                            #2
# class A:
#     def __init__(self,name):                    #this code error on data 
#         self.name= name
#    # # def hello(self,div):
#     # #     self.div = div
# class B(A):
#     def __init__(self, name,rollno):
#         super().__init__(name)
#       #  # super().hello(div=0)
#         self.rollno = rollno
# alpha = B("1",1290)
# print(alpha.rollno)
#print(alpha.name)
# # print(alpha.div())

                                                        # class method
                                                        #1 chenge name method
# class word:
#     name = "omkar wani"
#     def __init__(self,name):
#         word.name = name
# cl = word("omkar dada")
# print(cl.name)
# print(word.name)
                                                     #2 chenge name method
# class person:
#     name = "omkar wani"
#     def __init__(self,name):
#         self.__class__.name = name
# cl = person("omkar dada")
# print(cl.name) 
# print(person.name)   
                                                    #3 chenge name method
# class person:
#     name = "omkar wani"
#     @classmethod
#     def __init__(self,name):
#         self.name = name
# cl = person("omkar dada")
# print(cl.name)
# print(person.name)
                                                    # property
# class sub:                                          #1
#     def __init__(self,phy,chem,bio):
#         self.phy=phy
#         self.chem = chem
#         self.bio = bio
#     @property
#     def persontage(self):
#         return str((self.phy+self.chem+self.bio)/3)+"%"
# s1 = sub(90,96,94)
# print(s1.persontage)
# s1.phy = 90
# print(s1.persontage)
# s1.chem = 92
# print(s1.persontage)
                                                            #2
# class A:
#     def __init__(self,A,B,C):
#         self.A = A
#         self.B =  B
#         self.C = C
#     @property
#     def add(self):
#         return self.A + self.B +self.C 
# a1 = A(90,80,90)
# print(a1.add)
# a1.A = 100
# print(a1.add)

                                                            #polymorphism
                                                        # not use polymorphism 
# class complex:
#     def __init__(self,real,img):
#         self.real = real
#         self.img = img
#     def shownum(self):
#         print(self.real,"i +",self.img, "j" )
#     def operate(self,c3):
#         newreal = self.real + c3.real
#         newimg = self.img + c3.img
#         return complex(newreal ,newimg)
# c1 = complex(10,1)
# c1.shownum() 
# c2 = complex(5,10)  
# c2.shownum()                                                    # print(c2.shownum())
# c3 = c1.operate(c2)
# c3.shownum()
                                                        # polymorphism question
# class com:                                              # addition
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def printed(self):
#         print(self.x,"x +",self.y,"y")
#     def __add__(self, num3):
#         newx = self.x + num3.x
#         newy = self.y + num3.y
#         return com(newx,newy)
# num1 = com(2,6)
# num1.printed()
# num2 = com(3,5)
# num2.printed()
# num3 = num1 + num2
# num3.printed()
                                                        # subtration
# class sub:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def printed(self):
#         print(self.x,"x -",self.y,"y")
#     def __sub__(self,num):
#         newx = self.x - num.x
#         newy = self.y - num.y
#         return sub(newx,newy)
# n1 =  sub(2,5)
# n1.printed()
# n2 =  sub(4,7)
# n2.printed()
# n3 = n1 -n2
# n3.printed()
                                                            # multiplecation
# class sub:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def printed(self):
#         print(self.x,"x *",self.y,"y")
#     def __mul__(self,num):
#         newx = self.x * num.x
#         newy = self.y * num.y
#         return sub(newx,newy)
# n1 =  sub(2,5)
# n1.printed()
# n2 =  sub(4,7)
# n2.printed()
# n3 = n1 * n2
# n3.printed()
                                                    # division
# class sub:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def printed(self):
#         print(self.x,"x /",self.y,"y")
#     def __truediv__(self,num):
#         newx = self.x / num.x
#         newy = self.y / num.y
#         return sub(newx,newy)
# n1 =  sub(10,9)
# n1.printed()
# n2 =  sub(2,3)
# n2.printed()
# n3 = n1 / n2
# n3.printed()
                                                        #module 
# class sub:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def printed(self):
#         print(self.x,"x %",self.y,"y")
#     def __mod__(self,num):
#         newx = self.x % num.x
#         newy = self.y % num.y
#         return sub(newx,newy)
# n1 =  sub(9,10)
# n1.printed()
# n2 =  sub(2,4)
# n2.printed()
# n3 = n1 % n2
# n3.printed()
                                                    # example 1
# define a circle class to create a circle with radius usinng construstor. define an area()
# method the class which calculate the area of the circle. define a arameter() method of the class
# which allows you to parameter of the circle.
# class circle:
#     def __init__(self,radius):
#         self.radius = radius
#     def area(self):
#         print("area of circle: ",self.radius**2*(22/7))
#     def paramiter(self):
#         print("paramiter of circle: ",2*(22/7)*self.radius)
# c1 = circle(21)
# c1.area()
# c1.paramiter()
                                                                    #example 2
#define a employee class with attribute role,department,salary.this class also showdetails methods.
# class employee:
#     def __init__(self,role,depart,salary):
#         self.role = role
#         self.depart = depart 
#         self.salary = salary
#     def showdetails(self):
#         print("role: ",self.role)
#         print("department: ",self.depart)
#         print("salary:",self.salary)

# class engineer(employee):
#     def __init__(self, role, depart, salary,name,age):
#         super().__init__(role, depart, salary)
#         self.name = name
#         self.age = age
#     def showdetails(self):
#         print("name:",self.name)
#         print("age:",self.age)
# e1 = engineer("worker","technical","20,000","omkar",20)
# e1.showdetails()      

                                                                #example 3
# create a class called order which stores items & its price. use Dunder function __gt__() to convey that.
# order 1> order 2 if price of order 1> price of order 2.

# class order:
#     def __init__(self,item,price):
#         self.item = item
#         self.price = price
#     def __gt__(self,ord2):
#         return self.price > ord2.price
# ord1 = order("sugar",35)
# ord2 = order("tea",55)
# print(ord1>ord2)

# class student:
#     def __init__(self,name):
#         self.name = name
# s1 = student("Omkar")
# print(s1.name)

class sub:
    def __init__(self,phy,chem,bio):
        self.phy = phy
        self.chem = chem
        self.bio = bio
    @property
    def persontage(self):
        return str((self.bio+self.chem+self.phy)/3)
s1 = sub(90,98,82)
print(s1.persontage)        


