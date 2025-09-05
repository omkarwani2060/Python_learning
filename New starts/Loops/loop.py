# while loop

i = 1
while i <= 5:
    print("Good Morning..!")
    i=i+1

# print the number of 1 to 100
i = 1
while i<=100:
    print(i)
    i+=1


# print the number of 10 to 1
x = 10
while x>0:
    print(x)
    x-=1
print("END LOOP")

# print the multiplecation table of number n.

x = int(input("enter number:"))
i = 1
while i<=10:
    print(f"{x} * {i} = {i*x}")
    i+=1


# print the element of the following list using a loop.
i = [1,4,9,16,25,36,49,64,81,100]
idx = 0
while idx < len(i):
    print(i[idx])       # i[0],i[1],i[2],i[3],i[4]....
    idx+=1

name = ["spiderman","thor","batman","superman","dr strange","captain","hulk","ironman"]
i = 0
while i < len(name):
    print(name[i])
    i+=1


# reverse on list
 
name = ["spiderman","thor","batman","superman","dr strange","captain","hulk","ironman"]
i = 0
while i < len(name):
    str(print(reversed(name[i])))               # error on this problem
    i+=1

# search for a number x in this tuple using loop.
num = (1,4,9,16,25,36,49,64,81,100)
x = 25
i = 0
while i < len(num):
    if (num[i] == (x)):
        print("found this index",i)
    i+=1


# break keyword

# 1


# 2

name = ["omkar","ganesh","mahesh","vijay","ajay","amit","digu","jaggu"]
i = 0
x = "digu"
while i < len(name):
    
    if (name[i] == x):
        print("I am here.",i+1)
        break
    else:
        print(name[i])
    i+=1


# continue keyword

# skip the 5 number
i = 1
while i <= 10:
    if(i==5):
        i+=1
        continue
    print(i)
    i+=1

#2 print Odd number 
i = 1
while i <= 10:
    if (i%2==0):
        i+=1
        continue
    print(i)
    i+=1


# for loop

list = ["omkar","mahesh","ganesh","vijay","kunal"]
for i in list:
    print(i)


tup = (1,2,3,4,5,6)
for i in tup:
    print(i)

# for i in range(1,100):
#     print(i)


str = "helloDosto!"
for i in str:
    if (i=="D"):
        print("D is capital")
        break
    print(i)
else:
    print("END")


# print the element of the following list using a loop
list = [1,4,9,16,25,36,49,64,81,100]
for i in list:
    print(i)

# search for a number X in this tuple using loop.
list = [1,4,9,16,25,36,49,64,81,100]
for i in list:
    if(i == 16):
        print("number is found.",i)



list = (1,4,9,16,25,36,49,64,81,100,64)
x = 64
idx = 1
for i in list:
    if (i ==x):
        print("number is fOnud ",idx)
    idx+=1



# range function()

for i in range(5):          # stop
    print(i)

for i in range(2,7):        # start
    print(i)

for i in range(1,10,2):     # step
    print(i)


# print number of 1 to 100.
for i in range(1,101):
    print(i)

# print number of 100 to 1.
for i in range(101,0,-1):
    print(i)

# print the multiplecation table of a number n.
for i in range(0,100,10):
    print(i)


n = int(input("Enter Number:"))
for i in range(1,11):
    print(n*i)


# pass function()

for i in range(5):
    pass
if (i<0):
    pass
print("end code")

# practice                                 #1 WAP to find the sum of first n number.  
n = int(input("enter number:"))
sum = 0
for i in range(1,n+1):
    sum +=i
print("total sum:",sum)

n = 5                                               # while loop
sum = 0
x = 1
while x <= n:
    x+=1
    sum += x
print("sum" ,sum)

#2              wap to find the factorial of first n number.

n = 5 
fact = 1
for i in range(1,n+1):
    fact *= i
print("factorial:", fact)
                                                                        # while loop
n= 5
fact1 = 1
x = 1
while x<= n:
    fact1 *= x
    x +=1
print("fact:",fact1)
