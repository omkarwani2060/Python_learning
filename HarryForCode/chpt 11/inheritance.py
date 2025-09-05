# inheritance 


# multiple inheritance

# class student1:
#     subject = "math"
#     teacher = "omkar sir"
#     def show(self):
#         print(f"{self.subject} is best subject on teach the {self.teacher} on school.")
    
# class student2:
#     subject1 = "Science"
#     teacher1 = "mahesh sir"
#     def showline(self):
#         print(f"{self.subject1} is best subject on teach the {self.teacher1} on school.")
    
# class school( student1, student2):
#     holiday = "sunday"
#     def showpro(self):
#         print(f"the {self.holiday} is funday.")

# c = school()
# a = student1()
# b = student2()


# c.showpro()
# c.show()
# c.showline()


#multilevel inheritance

# class bigari:
#     salary = "six Hundred"
#     def show(self):
#         print(f"salary of Bigari is {self.salary}.")
    
# class mistari(bigari):
#     salary2 = "one thousand two hundred"
#     def show1(self):
#         print(f"salary of mistari is {self.salary2}.")
    
# class thekedar(mistari):
#     salary3 = "two thousand"
#     def show2(self):
#         print(f"salary of thekedar is {self.salary3}.")

# a = bigari()
# b = mistari()
# c = thekedar()

# print(c.salary)
# print(c.salary2)
# print(c.salary3)

# class one:
#     number = "one"
#     def show(self):
#         print(f"{self.number} is start.")

# class two(one):
#     number2 = "two"
#     def showpro(self):
#         print(f"{self.number2} is second.")

# class three(two):
#     number3 = "three"
#     def showpro2(self):
#         print(f"{self.number3} is start.")

# a = one()
# b = two()
# c = three()
# print(c.number3)
 

# super()  keyword

class Employee():
    def __init__(self):
       print(f"contractor is employee")
    a = 1
class programmer(Employee):
    def __init__(self):
       print(f"contractor is programmer")
    b = 2
class coder(programmer):
    def __init__(self):
        super().__init__()
        print(f"contractor is Coder")
    c = 3

k = coder()
print(k.b)
# l = programmer()
# print(l)
