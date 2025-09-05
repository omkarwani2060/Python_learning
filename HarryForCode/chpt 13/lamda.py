from functools import reduce

# lambda function

sqaure = lambda x:x*x
print(sqaure(6))

add = lambda x,y,z: x+y+z
print(add(7,3,4))


# join keyword

l = ["omkar","sadashiv","wani"]
fix = " :: ".join(l)
print(fix)

# map 

l = [1,2,3,4,5]
square = lambda x:x*x
sqmap = map(sqaure,l)
print(list(sqmap))

# filter 

k = [2,3,4,5,66,7,84,87,90]
def even(n):
    if (n%2 == 0):
        return True
    return False
onlye = filter(even ,k)
print(list(onlye))

# reduce 

l = [1,2,3,4,5]
def sum(a,b):
    return a+b
print(reduce(sum , l))