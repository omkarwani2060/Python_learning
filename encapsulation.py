# achieveing encapsulation by private

class A:                # parent class
    def __init__(self,a):
        self.__a = a    # the variable is private  variable
    def show(self):
        print("private variable : ",self.__a)       #printing the private using function

class B(A):             # child class
    def __init__(self,b):
        super().__init__(b)
    def showB(self):
        print(self.__a)
# creating an object of class B
obj = A(20)
obj.show()





# achieveing encapsulation by protected

class A:            #parent class 
    def __init__(self,a):
        self._a = a  # this variable a is protected variable
    def show(self):
        print("protected variable: ",self._a)

class B(A):         #child class
    def __init__(self,b):
        super().__init__(b)
    def showB(self):
        print("variable value : ",self._a)

# creating an object of class B

obj = B(50)
obj.showB()




