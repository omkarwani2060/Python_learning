# classmethod

class k:
    a =1
    @classmethod    # class method to print on the class attribute not instance attribute. 
    def show(cls):
        print(f"the class attribute of a is {cls.a}.")
    
e = k()
e.a= 45
e.show()

# property and  settter method

# class employee:
#     a = 1
#     @property
#     def name(self):
#         return f"{self.fname} {self.lname}"
    
#     @name.setter
#     def name(self,value):
#         self.fname = value.split(" ")[0]
#         self.lname = value.split(" ")[1]
# e = employee()

# e.name = "omkar wani"
# print(e.fname,e.lname)


# operator overloading 

class no:
    a =1
    b =2
    def __init__(self,n):
        self.n = n

    def __add__(self,num):
        return self.n + num.n
    
n = no(3)
m = no(20)

print(n+m)

       