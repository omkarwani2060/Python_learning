# create class

# class first1:
#     name = "omkar"
# student = first1()
# print(student.name)



# class emp:              # class is (emp)  
#     age = 20
#     lang = "English"
# employe = emp()     # object is (employe)
# employe.name = "omkar"      # this is instance attribute
# print(employe.name,employe.lang,employe.age)

# instance attribite first preference

# class emp:             
#     age = 20
#     lang = "English"
# employe = emp()    
# employe.lang = "Marathi"    # this is instance attribute 
# print(employe.lang,employe.age)

#method in class

# class emp:
#     salary = 120000
#     age = 20

#     def getInfo(self):          # methos pass argument on (self)
#         print(f"The Job Salary : {self.salary} and your age : {self.age}.")
# job = emp()
# job.getInfo()  # emp.getInfo(job)

  
# conctructor method

class ok:
    name = "omkar"
    age = 20

    def __init__(self, name, salary, age):     # dunder method. which method is automatically called
        self.name= name
        self.salary = salary
        self.age = age 
        print("I am Creating a 'OBJECT' ")

    def getinfo(self):
        print(f"this is name: {self.name} and person age: {self.age}.")
    
done = ok("omkar",90000,20)
# done.getinfo()
# thanks = ok()
print(done.name,done.salary,done.age)


