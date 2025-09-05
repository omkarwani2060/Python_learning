# a = 12
# def num():
#     # global a            # global keyword
#     a = 20
#     print(a)

# num()
# print(a)


# enumarate keyword 

# l = [ 12,65,32,23]

# index = 0
# for item in l:
#     print(f"the item at index {index} is {item}")


#this write on enumerate program 

# for index , item in enumerate(l):
#     print(f"the item at index {index} is {item}")



# list comprehensions

mylist = [ 1,3,4,9,15,16]
# square = []
# for item in mylist:
#     square.append(item * item)

# list comprehensions write

square= [i*i for i in mylist]

print(square)