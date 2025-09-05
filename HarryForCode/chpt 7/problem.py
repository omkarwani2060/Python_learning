# Quection 1

# a = int(input("enter number: "))

# for i in range(1,11):
#     print(f"{a}*{i}= {a*i}")

 # Question 2

# l =["sarthak","omkar","viajay","samir","sarvi"]
# for i in l:
#     if (i.startswith("s")):     #start s name on student
#         print(f"hello {i}")

# quection 3
# a = int(input("enter number: "))
# i = 1
# while (i<11):
#     print(f"{a}*{i}= {a*i}")
#     i+=1

# quection 4

# n = int(input("enter number:"))
# for i in range(2,n):
#     if(n%i)== 0:
#         print("this is not prime")
#         break
# else:
#     print("this is prime")

# quection 5

# n = int(input("Enter value: "))
# i =1
# sum = 0
# while (i<=n):
#     sum += i 
#     i+= 1
#     print(sum)

# quection 6

n = int(input("enter number: "))
p = 1
for i in range(1,n+1):
    p = p*i
print(f"number{n}and factorial is {p}")

# quection 7

# star = int(input("Enter Number: "))
# for i in range(1,star):
#     print()

#quection 8

# n = int(input("Enter Number: "))
# for i in range(1,n+1):
#     print(" "* (n-i),end="")
#     print("*"*(2*i-1),end="")
#     print("")

# quection 9

# k = int(input("enter number: "))
# for i in range(1,k+1):
#     print("*"* i,end="")
#     print("")

# quection 10

# n = int(input("Enter number: "))
# for i in range(1,n+1):
#     if (i==1 or i==n):
#         print("*" * n,end= "")
#     else:
#         print("*",end="")
#         print(" "*(n-2),end="")
#         print("*",end="")
#     print("")


# quection 11

n = int(input("enter number: "))
for i in range(1,11):
    print(f"number{n} * {11-i} reverse table : {n * (11-i)}")
