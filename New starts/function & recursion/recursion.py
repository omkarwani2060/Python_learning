# def show(n):
#     if(n==0):               # base case
#         return
#     print(n)
#     show(n-1)
# show(5)

# factorial print
# def fact(n):
#     if (n==1):
#         return 1
#     return fact(n-1)*n
# print(fact(5))

# write a recursion function to calculate the sum of first n natural number.

def nat(n):
    if(n==1):
        return 1
    else:
        return nat(n-1)+n
print(nat(12))

#write a recursive function to print all element in list.

# heroes =["santaji","chhratrapati","shivaji","maharaj","danaji","kondaji","tanaji"]
# def fun(list,idx=0):
#     if idx==len(list):
#         return 
#     else:
#         print(list[idx])
#         fun(list,idx+1)
# fun(heroes)