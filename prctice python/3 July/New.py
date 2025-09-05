print("Hello Coder")

#My_name= input("Enter Your Name:")
#print(My_name)

My_College="G H Raisoni College"
#print(My_College.capitalize())
a = My_College.center(50)
print(a)

# winner = "Yellow"
# if winner=="Green":
#     print("Do not Correct!..")
# elif winner == "Yellow":
#     print("You are Winner!..")
# else:
#     print("you are Looser")

# number = 90
# if (number % 7) == 0:
#     print("this number by 7")
# else:
#     print(" number not by 7")

# list1 = [1,2,3,4,12,32,83,98,21,18]
# list1.append(29)
# print(list1)
# list1.sort()
# print(list1)
# list1.reverse()
# print(list1)
# list1.pop(1)
# print(list1)

New_tuple = ("om",21,72,90.00,89.56,"dada")
# print(New_tuple.count(21))
# print(New_tuple[4])

Dict1 = {"name":"omkar",
        "Cgpa":7.98,
        "college":"GHRaisoni",
        "HomeTown":"karegoan"
        }
print("Dictionary =",Dict1)
print(Dict1.values())
print(Dict1.keys())
print(Dict1["name"])
print(Dict1["HomeTown"])
Dict1["name"] = "Omkar Wani"
print(Dict1["name"])
print(Dict1 )
#Nested Dict
Nest_Dict = {"name" : "Omkar",
             "Sub": {"chem": 90,
                    "hindi": 80,
                    "marathi": 88}}
print(Nest_Dict["Sub"]["chem"])

set2 = {1,2,3,4,2,4,2,1,9}
print(set2)
set2.add(10)
set2.add(20)
set2.remove(9)
print(set2)

num = 5
i = 0
while i <= 10:
    if i == num:
        i+=1
        continue
    print(i)
    i+=1

i = 1
while i<=10:
    if (i % 2 == 0):
        i +=1
        continue
    print(i)
    i+=1

list1 = "Omkar"
for i in list1:
    print(i)

list1 = ["sun","mon","tues","thes","wed","fri","sat"]
x = "fri"
n =1
for i in list1:
    if (i == x):
        print(f"this day Fun day",i,"day")
    n +=1

for i in range(5,10,2): # first ->start #second ->stop # third ->step
    print(i)

for i in range(12,121,12):
    print(i)

'''n = int(input("enter Number:"))
mul = 1
for i in range(1,n+1):
    mul*=i
print("mul:",mul)'''

#function

def mul(a,b):
    mul = a*b
    print("mul:",mul)
mul(10,20)

def hello():
    print("Ram Krushna Hari")
hello()

def avg(a,b,c):
    avg = (a+b+c)/3
    print("average:",avg)
avg(10,20,30)

num = [1,2,3,4,5,6,7,8,9]
def fun1(list):
    print(len(list))
fun1(num)
    
def fact(n):
    fact = 1
    for i in range(1,n+1):
        fact*=i
    print("factorial:",fact)
fact(5)

# def Converter(Usd_val):
#     Inr_val = Usd_val * 83
#     print(Usd_val,"Usd Val",Inr_val,"INR_val")
# Converter(10)
# fact(10)

#recurission

'''def show(n):
    if (n == 0):
        return 0
    print(n)
    show(n-1)
show(5)
'''

'''def fact(n):
    if (n ==1 ):
        return 1
    else:
        return fact(n-1)*n
print(fact(10))'''

'''def fact(n):
    if (n == 1):
        return 1
    else:
        return fact(n-1)*n
print(fact(6))'''

# number = [18,27,90,92,14,148]
# def fun(list1,ind=0):
#     if ind == len(list1):
#         return 
#     else:
#         print(list1[ind])
#         fun(list1,ind+1)
# fun(number)   

# oops
'''class hello:
    name = "Omkar Wani"
h1 = hello()
print(h1.name)'''

'''class emp:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
e1 = emp("patel",100000)
print(e1.name,e1.salary)
'''

'''class God:
    def __init__(self,Dev,palace):
        self.name = Dev
        self.palace = palace
G1 = God("Mahadev","kedarnath")
G2 = God("Ram", "Ayodhya")
print(G1.palace,G1.name)
print(G2.name,G2.palace)'''

'''class enqury:
    def __init__(self,b_name,b_price):
        self.b_name = b_name
        self.b_price = b_price
        enqury.addr = "Shirur"
C1 = enqury("spelender","90,000")
print(C1.b_name,C1.b_price,C1.addr)'''

'''class emp:
    def __init__(self,name,salary,age,blood,married):
        self.name = name
        self.salary = salary
        self.age = age
        self.blood = blood
        self.married = married
    def info(self):
        print(f"employee name: ",self.name,"|| salary:",self.salary,"|| age: ",self.age)
    def per_info(self):
        print(f"Emp Blood: ",self.blood,"|| Emp married status: ",self.married)
e1 = emp("omkar","20,000",20,"A+","Unmarried")
e1.info()
e1.per_info()'''            # method

'''class student:
    def __init__(self,math,chem,phy):
        self.math = math
        self.chem = chem
        self.phy = phy
    def avg(self):
        print(f"Average: ",(self.math+self.chem+self.phy)/3)
s1 = student(90,90,90)
s1.avg() ''' 

'''class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def avg(self):
        sum = 0
        for i in self.marks:
            sum += i
        print(f"hi",self.name,"your avg is",sum/3)
s1 = student("omkar",[90,60,30])
s1.avg()'''
        
'''class college:
    @staticmethod
    def student():
        print("G H Raisoni college")
c1 = college()
college.student()'''

# abstraction

'''class car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.cluch = False
    def car_start(self):
        self.acc = True
        self.cluch = True
        print("car start..")
car1 = car()
car1.car_start()      '''

'''class account:
    def __init__(self,ac_no,bal):
        self.ac_no = ac_no
        self.bal = bal
    def Debit(self,amount):
        self.bal -= amount
        print(f"Rs.",amount,"Was Debited.")
        print(f"Total Balance: ",self.bal,"Rs")
    def Credit(self,amount):
        self.bal += amount
        print(f"Rs.",amount,"Was Credited.")
        print(f"Total Balance:",self.bal,"Rs")
ac1 = account(1001,2000)
ac1.Credit(1000)
ac1.Debit(100)'''


class student:
    def __init__(self,name):
        self.name = name
s1 = student("omkar")
print(s1.name)
# del s1
# print(s1.name)

# private method
class ok:
    def __hide(self):
        print("I am hide")
    def not_hide(self):
        print("i am not hide")
T2 = ok()
T2.not_hide()
# T2.__hide()
        
#inheritance                # single
'''class div1:
    def __init__(self,name,no):
        self.name = name
        self.no = no
    def A(self):
        print(f"name:",self.name,"and","No:",self.no, "first win")
class div2(div1):
    def __init__(self,name,no):
        self.name = name
        self.no = no
    def B(self):
        print(f"name:",self.name,"and","No:",self.no)
d1 = div2("omkar",101)
d1.A()
d1.B()
'''

# multi-level inheritance
'''class worker:
    def __init__(self,name):
        self.name = name
    def name(self):
        print(f"I am Worker..",self.name)
class Superv(worker):
    def __init__(self,name1):
        self.name1 = name1
    def name1(self):
        print("I am SuperV..",self.name1)
class Hr(Superv):
    def __init__(self,name2):                                    # Do not Run This Code
        self.name2 = name2
    def name2(self):
        print("I am Hr.. ",self.name2)
A = Hr("High Position")
B = Superv("medium Position")
C = worker("lower Position")
#print(C.name())
print(C.name)
print(A.name2())
'''

class car:
    def __init__(self,name):
        self.name = name 
class Honda(car):
    def __init__(self, name1,name):
        super().__init__(name)
        self.name1 = name1
car1 = Honda("Aura","BMW")
car1.name1