# while loop 

sum = 0
n = int(input("number :  "))
while n>0:
    sum = sum + n
    n =n - 1
    print("sum : ",sum)
print("thank you")


# while loop with else 

sum = 0
n = int(input("enter number: "))
while n>0:
    sum = sum + n
    n =n - 1
    print("sum: ",sum)
else:
    print("loop error")

# simple for loop

word = ["amit","sunil","mahesh","digu","karan","maharaj"]
for i in word:
    print(i,'=',len(i))

# nested for loop

for i in range (1,6):
    for j in range (i):
        print("*",end="")
    print()

# same to reverse on for loop

for i in range (5,0,-1):
    for j in range (i):
        print("*",end="")
    print()


# even & odd number 

x = int(input("enter any value: "))
if x%2==0:
    print("odd value")
else :
    print("even value")

