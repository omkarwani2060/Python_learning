# greatest number of three number  quection 1

def fun(a,b,c):
    if (a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c
a = 20
b = 56
c = 100
print(fun(a,b,c))

# f to c  quection 2

# def fun1(f):
#     return 5*(f-32)/9
# f = int(input("Enter number: "))
# print(fun1(f))

#                   quection 3


# def sum(n):
#     if (n==1):
#         return 1
#     return sum(n-1)+n
# print(sum(5))
    

# quection 4

# def pattern(n):
#     if n == 0:
#         return
#     print("*"* n)
#     pattern(n-1)
# pattern(7)
   

# quection 5

def mul(n):
    for i in range(1,11):
        print(f"number {n} * {i}= {n*i}")
mul(6)

