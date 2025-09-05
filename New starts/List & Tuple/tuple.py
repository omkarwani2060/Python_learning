# syntax tuple
tup = (1,2,3,4,5,6,7)
print("Tuple:",tup)
print(type(tup))        # type is tuple 
print(len(tup))

tup1 = (2,2+7,1+4,5+5)
print(tup1)

# tuple slicing

name = ("omkar","mahesh","ganesh","vijay","sunil","dilip")
print(name[1:3])     #inexing value
print(name[1:])      #all value in 1 index after
print(name[:4])      #all value in 4 index before
print(name[-4:-1])   # value in (-4,-3,-2)in index


# tuple methods

tup = (2,6,8,2,7,8,9,2,3,2)
print(tup.index(3))         # index value in 3 that value is 8
print(tup.count(2))         # the number of 2 in tuple to count

