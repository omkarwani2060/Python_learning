# 2d and 3d vector create
#quection1

# class twodvector:
#     def __init__(self,i,j):
#         self.i = i
#         self.j = j 
#     def show(self):
#         print(f"the vector is: {self.i}i + {self.j}j.")    

# class threedvector(twodvector):
#     def __init__(self,i, j, k):
#         super().__init__(i,j)
#         self.k = k
#     def show(self):
#         print(f"the vector is: {self.i}i + {self.j}j + {self.k}k.")

# a = twodvector(3,6)
# a.show()
# b = threedvector(8,4,2)
# b.show()

# quection 2

# class animals:
#     pass
# class pets(animals):
#     pass
# class dog(pets):
#     def bark(self,a):
#         self.a = a
#         print(f"Dogs are Bark on {self.a}.")

# a1 = dog()
# a1.bark("bow bow bow!..")   


# quection 3 


# class employee:
#     salary = 280
#     increment = 20

#     @property
#     def salaryafterincrement(self):
#         return (self.salary + self.salary * (self.increment/100))
    
#     @salaryafterincrement.setter
#     def salaryafterincrement(self,salary):
#         self.increment = ((salary / self.salary) -1)*100

# e = employee()
# e.salaryafterincrement = 270.10
# print(e.increment)        
        

# quection 4
# complex number sum

# class complex:
#     def __init__(self , i, j):
#         self.i = i
#         self.j = j

#     def __add__(self,c2):
#         return complex (self.i + c2.i, self.j+c2.j)
#     def __mul__(self,c2):
#         return complex (self.i * c2.i, self.j*c2.j)
    
#     def __str__(self):
#         return f"{self.i}+{self.j}j"
    

#     def __str__(self):
#         return f"{self.i}i*{self.j}j"
    
# c1 = complex(1,2)
# c2 = complex(5,7)
# print(c1*c2)
# print(c1+c2)



# quection 5

# class vector:
#     def __init__(self,i):
#         self.i = i
        
#     def __add__(self,a1):
#         return self.i + a1.i
        
# f = vector(3)
# v = vector(6)
# print(f+v)

# quection 6

class vector:
    def __init__(self,l):
        self.l = l
    def __len__(self):
        return len (self.l)

a1 = vector([1,2,3,5,9])
print(len(a1))



