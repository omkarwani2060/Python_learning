  # single ineritance

class parentclass:           # parent class
    def function1(self):     # parent class property 
        print("parent class function called ")

class childclass(parentclass):  #child class with inhent parent class
    def function2(self):        # child class property
        print("chind class function called ")

# creating an object of childclass
c1 = childclass()
c1.function1()
c1.function2()




# multilevel inheritance

class A:
    def function1(self):
        print("A class function called")

class B(A):
    def function2(self):
        print("B class function called ")

class C(B):
    def function3(self):
        print("C class function called ")
# creating on object of C class
c1 = C()
c1.function1()
c1.function2()
c1.function3()




# multiple inheritance 

class A1:
    def function1(self):
        print("class A1 function called ")
class B1:
    def function2(self):
        print("class B1 function called ")
class C1(A1,B1):
    def function3(self):
        print("class C1 function called")
# creating an object of C1 class 
c1 = C1()
c1.function1()
c1.function2()
c1.function3()



# hierarchical inheritance 

class A:  # parent class
    def function1(self):
        print("class A function called")
class A1(A):    # child class
    def function2(self):
        print("class A1 function called")
class A2(A):       # child class
    def function3(self):
        print("class A2 function called")

# creating 2 objects 1 for class A1 and 2 for class A2 
a1 = A1()
a2 = A2()
# a3 = A()
a2.function3()
a1.function2()
# a3.function1()
a1.function1()




# hybrid inheritance 

class A1: # parent class 
    def function1(self):
        print("the class A1 is function called")
class A2(A1): # child class
    def function2(self):
        print("the class A2 is function called ")
class A3(A1): # child class 
    def function3(self):
        print("the class A3 is function called ")
class A4(A3,A2): # child class
    def function4(self):
        print("the class A4 is function called ")

# creating an object of class A4

a4 = A4()
a4.function4()
a4.function1()
a4.function2()
a4.function3()