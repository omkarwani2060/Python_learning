# create tuple 
t1 = ("banana","apple",1,2,3,4,5,6,7,10.23,19.24,1,2,4)
print("tuple :",t1)

# lenth of tuple 
t2 = (1,2,32.3,31,8,"king",2,"dada")
print("size : ",len(t2))

# indexing / slicing

t3 = ("banana","apple",1,2,3,4,5,6,7,10.23,19.24,1,2,4)
print("current tuple: ",t3)
print("size: ",len(t3))
# access the index of 1 value
print("index 1 value: ",t3[1])
# access the value between 1 to 6 index
print("between 1 to 6:",t3[1:6])
# access till on index 8
print("till index 6: ",t3[:8])
# access last value in tuple 
print("last value: ",t3[-1])

# convert tuple into list

t1 = ("sourabh","modi",1,3,4,5,3,19,2.23,10.01)
print("current tuple: ",t1)
x = list(t1)
print("convert list:",x)



#tuple construtor
t2 = (("modi","yogi","shinde","bhide"))
print(t2)           # note on double round-brackets


# add item but after converting tuple into list
h1 = ("omkar","mahesh","vijay",1,2,3,3.9)
print("current tuple: ",h1)  # before convert
print(type(h1))
x = list(h1)
print("convert list :", x)      # after convert list
print(type(x))
x[2] = "amit"               # add item into list
print("updated list:",x)
y = tuple(x)        # convert list into tuple again
print("updated tuple: ",y)

# loops with tuple 

# for loop with tuple 

k = ("omkar","mahesh","kartik","shree")
for i in k:
    print(i)

# while loop with tuple

h = ("lion","tiger","rabbit","zebra")
i = 0
while i<len(h):
    print(h[i])
    i = i + 1
else:
    print("finish loop")

# compare tuple 
tuple1 = (1,2,3,4)
tuple2 = (1,2,3,7)

# equal to tuple1 and tuple2
print(tuple1 == tuple2)
#  graeter than tuple2
print(tuple1 < tuple2)
