# Exception create

a = int(input("enter the value a: "))  # input : 10
b = int(input("enter the value b: "))   # input : 0
c = a/b         # exception occur on runtime because division by zero

print("answer :",c)
print("bye")

#exception method


try:
    # the code which is written try can be occur on runtime 
    a = int(input("enter the value a: "))  # input : 10
    b = int(input("enter the value b: "))   # input : 0
    c = a/b      
    print("answer :",c)
except Exception as e :
    # this block will run when exception occur
    print("exception caught: ",e)
print("bye")


# many exception 

try:
    print(x)
except NameError:
    print("variable not define")
except :
    print("exception caught")

# how to use else part on exception 

try:
    print("hello")
    # print(x)
except:
    print("something went wrong")
else:
    print("nothing went wrong")



# finally block
                #the block which run compulsary if error occur or not
try:
    print("hello")
except:
    print("exception caught")
finally:
    print("finally block")

# exceptio run
try:
    print(hello)
except:
    print("exception caught")
finally:
    print("finally block")



# user defined exception 

class myexception(Exception):
    pass
c = 24
if c>5:
    raise myexception("something went wrong")



