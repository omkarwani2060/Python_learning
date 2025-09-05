
# example 1 

class RBI:  #abstract class 
    def interest(self):     #abstract method
        pass
class SBI(RBI):  #child class
    def interest(self):     #SBI interest implement here
        print("SBI interest is 5% ")
class HDFC(RBI):     #child class 
    def interest(self):     #HDFC interest implement here
        print("hdfc interest is 8% ")

# creating on object of class SBI 
s = SBI()
# creating on object of class HDFC
h = HDFC()

s.interest()    #SBI interest method called 
h.interest()    #HDFC interest method called




# example 2

class ANIMALS:
    def move(self):
        pass
class DOG(ANIMALS):
    def move(self):
        print("i can bark....! ")
class SNACK(ANIMALS):
    def move (self):
        print("I can hisss....! ")
d = DOG()
s = SNACK()

d.move()
s.move()