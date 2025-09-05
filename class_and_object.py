# create class

class myclass:
    x = 2       # property of class
print(myclass)



# create object

class myclass:
    x = 5    # property of class
    # creating object from class
m1 = myclass()       # m1 is objects of class myclass
print(m1.x)


# calling function  by object

class myclass:
    def myfunction(self):       # property of myclass
        print("hello python..!")
m1 = myclass()          # creating on objects
m1.myfunction()

# create constructor

class myclass:
    # create  a constructor
    def __init__(self):          
        print("this is my constructor")
    # create object 
m1 = myclass()    




# change the value by object

class myclass:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def myfunction(self):
        print("my name is : "+self.name)

m1 = myclass("sunil",34)
m1.age
m1.name

# creating  on object 
m1.age = 45
print("age  : ",m1.age)

m1.name = "omkar"
print("name : ",m1.name)

# changing the age using object
m1.age = 29
print("age : ",m1.age)

# deleted the object 
del m1.age
print("Age : ",m1.age)          # this function on error that "" 'myclass' object has no attribte 'age' ""


