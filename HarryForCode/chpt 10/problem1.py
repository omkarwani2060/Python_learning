# quection 1

# class programmer:
#     company= "microsoft"

#     def __init__(self,name,salary,age):
#         self.name= name
#         self.salary=salary
#         self.age=age
# p = programmer("dadya",200000,20)

# print(p.name,p.age,p.salary,p.company)
# r = programmer("papya",400000,25)
# print(r.name,r.age,r.salary,r.company)


# quection 2

# class calculater:
#     def __init__(self,n):
#         self.n = n
#     def square(self):
#         print(f"this square is {self.n*self.n}") 
#     def Cube(self):
#         print(f"this Cube is {self.n*self.n*self.n}")
#     def squareroot(self):
#         print(f"this squareroot is {self.n**1/2}")  
# k = calculater(16)
# k.square()
# k.Cube ()
# k.squareroot()    

# quection 3

# class demo:
#     a = 0       # class method
# k = demo()
# print(k.a)
# k.a = 5     # instance method 
# print(k.a)

# quection 4


# class calculater:
#     def __init__(self,n):
#         self.n = n
#     def square(self):
#         print(f"this square is {self.n*self.n}") 
#     def Cube(self):
#         print(f"this Cube is {self.n*self.n*self.n}")
#     def squareroot(self):
#         print(f"this squareroot is {self.n**1/2}") 
#     @staticmethod
#     def hello():
#         print("hello Friends!..") 
# k = calculater(16)
# k.hello()
# k.square()
# k.Cube ()
# k.squareroot() 


# quecton 5 

class train:
    def __init__(omkar,trainno):
        omkar.trainno = trainno     # quection 6 is parameter change on self replace that "omkar"
    def book(self, fro, to):
        print(f"Ticket is Booked in Train no: {self.trainno} from {fro} to {to}.")
    def getstatus(self):
        print(f"Train no {self.trainno} is running on time.")
    
    def getfare(self,fro,to):
         print(f"Ticket is fare in Train no: {self.trainno} from {fro} to {to}.")

trainname = train(3049)
trainname.book("pune","paithan")
trainname.getstatus()
trainname.getfare("pune","paithan")

