# method overloading

class hello:
    def function(self):
        print("function with 0 argument ")
    def function(self,a):
        print("function with 1 argument ")
    def function(self,a,b):
        print("function with 2 argument ")
# creating with object of class hello
h = hello()
h.function(15,24)


# method overriding 

class h1:
    def function(self,a):
        print("class h1 function called")
class h2(h1):
    def function(self,a):
        print("class h2 function called")
        # super method calling the method of class h2
        super().function(19)
class h3(h2):
    def function(self,a):
        print("class h3 function called")
        super().function(109)

# creating an object of class h3
m = h3()
m.function(9)