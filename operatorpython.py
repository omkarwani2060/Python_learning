
print("arithemetic operators")

# addition operation 
x = 25
y = 25
z = x+y
print("addition :",z)

# subtration operation 
x = 25
y = 26
z = x-y
print("substration :",z)

# multiplecation operation 
x = 10
y = 25
z = x*y 
print("multipiecation :",z)

# divition operation 
x = 15
y = 3
z = x/y
print("divition : ",z)

# module operation
x = 20
y = 20
z = x%y
print("module :",z) 

# doudle ++ operation 
x = 2
y = 3
z = x+y
print("doudle ++ operation: ", z)






print("assignment operater") 

# equal to operation
x = 5   # x=5
print("x = ", x)

# addition and equal to operation
x = 10
x += 25  # x= x+25
print("x = ", x)

# substration and equal to operation 
x = 50
x -= 20  # x = x-20
print("x = ",x)

# multiptication operation 
x = 20
x *= 10  # multiplication = x * 10
print("x = ", x)

# ^= operation 
x = 5
x ^= 2  # x = x ^ 2 
print("x = ", x)





print("comporison operation") 

# equal to equal to operation 
x = 5
y = 4
print(x == y)

# not equal to operation 
x = 6
y = 10
print(x != y)

# greater than opration 
x = 15
y = 10
print(x < y)

# less than operation 
x = 100
y = 25
print(x > y)

# grater than equal to operation 
x = 10
y = 20
print(x <= y)





print("logical operation") 

# and operator
x = 10
print(x<1 and x>6)

# or operator 
x = 10
print(x>5 or x<5)

# not operation 
x = - 10
print(not x)





print("identity operation ")

# IS operator 
x = ["apple","mongo"]
y = ["apple","mongo"]
z = x 
print( x is y ) # the object is not matching that why is give is false 
print( x is z ) #the object is matching that true



print("menmbership operator ")

# IN operator 
x = ["ajay","karan","mahesh","amit"]
print("jagadeesh" in x)
print("amit" in x)

# IN NOT operator 
x = ["mahesh","amit","karan"]
print("jagadeesh" not in x)
print("karan" not in x)


print("**operator precedence**")

a = 8
b = 3
c = 5
d = 2
e = 2
f = 5
x = (a+b)*c**d//e+f
print("value of x :",x)

z = a+(b*c)/d**e-f
print("value of z :",z)