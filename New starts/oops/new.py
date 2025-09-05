
# class std:                                  #create class                       
#     name = "Omkar wani"
# s1 = std()                                  #crete object
# print(s1.name)

# s2 = std()
# print(s2.name)


# class car:
#     model ="honda"
#     brand ="scorpio"
# car1 = car()
# print(car1.brand)

                                                        #create Constructor                 __init__ fuunction
# class student:                                  # create class        
#     def __init__(self,fullname,marks):
#         self.name=fullname
#         self.marks = marks
#         print("constructor adding omn code...")
# s1= student("vijay",90)
# print(s1.name,s1.marks)
# s2= student("babu",88)
# print(s2.name,s2.marks)

# class hotel:
#     def __init__(self,order,price):
#         self.order=order
#         self.price=price
# h1 = hotel("VADAPAV",15)
# print(h1.order,h1.price)
# C3 = hotel("MISAL PAV",60) 
# print(C3.order,C3.price)

                                                        #class & instance attribute
# class collage:
#     collage= "Raisoni"                      # class.atr create
#     name = "default name"             # default value
#     def __init__(self,name,age):
#         self.name = name                    #obj.atr create
#         self.age  = age
# c1 = collage("omkar",20)
# print(c1.name,c1.age)                       #obj.atr
# print(c1.collage)                           #class.atr 
# print(collage.collage)                      #class.atr 
# c2 = collage("mahesh",21)
# print(c2.name,c2.age)
# print(collage.collage)
# print(collage.name)

                                            # methods
# class student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def hello(self):
#         print("hello",self.name,"your age is")
#     def get_marks(self):
#         return self.age

# s1 = student("omkar",20)
# s1.hello()
# print(s1.get_marks())
                                            #practice que
# create student class that takes names & marks of 3 subject as argument in constructor.. then create a method to print the avg.
# class student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def avg(self):
#         sum = 0
#         for i in self.marks:
#             sum += i
#         print("hi",self.name, "your are average score is",{sum/3})
# s1 = student("omkar",[90,94,98])
# s1.avg()
# s2 = student("mahesh",[98,87,61])
# s2.avg()

                                                # static methods
# class student:
#     @staticmethod                 #decorator
#     def ok():
#         print("hello world")
# s1 = student                  # 1st output
# s1.ok()
#student.ok()                    # 2nd output

# class man1:
#     def __init__(self,name,age):
#         self.name = name
#         self.age =  age
#     @staticmethod
#     def hello():
#         print("hello... my name is Omkar")
# man1.hello()

                                                    # abstractions
# class car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.cluch = False
#     def car1(self):
#         self.cluch = True
#         self.acc = True
#         print("Car started...")
# car12=  car()
# car12.car1()

                                                                    # encapsulations
#create account class with 2 attribute balance & account no.
# create method for debit,credit & printint the balance.
# class account:                                                            # method 1 
#     def __init__(self,accountno,balance):
#         self.balance = balance
#         self.accno = accountno
#     def amount(self):
#         a = self.balance - 100
#         b = self.balance - a
#         print("debited balance:",b)
#         c = self.balance + 50
#         bd =  c - self.balance
#         print("credited balance:",bd)
#         print("acc no:",self.accno,"balance:",self.balance)
# acc1 = account("omkar",1200)
# acc1.amount()

class account:                                                  # method 2
    def __init__(self,accno,bal):
        self.accno = accno
        self.bal = bal
    def debit(self,amount):
        self.bal -= amount
        print("Rs.",amount,"was debited.")
        print("Total balance of: ",self.bal,"Rs")
    def credit(self,amount):
        self.bal += amount
        print("Rs.",amount,"was credited.")
        print("Total balance is: ",self.bal,"Rs")

acc1 = account(12345,15000)
acc1.debit(2000)
acc1.credit(5000)
