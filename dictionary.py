# create dictionary
d1 = { 1: "omkar",2: "mahesh", 3: "om" ,4: "omkar",'A':'b','app':'google'}
print(d1)
 # datatype is dictionary is dict
print(type(d1))    

# list into dictionary store on a single key
d2 = {1:"java",2:"python",'a':["omkar","mahesh", "amit","karan","ajay"]}
print(d2)
# tuple into dictionary store on a single key
d3 = {1:"omkar",2:"mahesh","app":("google","telegram","insta","facebook")}
print(d3)


# access the value on dictionary

d1 = {1:"omkar",2:"mahesh",3:"aakash",4:"kishor",5:"pradip"}
print("current dict:",d1)
# access the value using key
x = d1[2]
print(x)
# access the value using get()
y = d1.get(4)
print(y)
# access thr value using items()
z = d1.items()
print(z)


# change the value 

l1 = {1:"java",2:"python",3:"php",4:"c#",5:"c++"}
print("current dict: ",l1)
# change on key
l1[4] = "rube"          
print("updated dict in key(): ",l1)
# change of dict on updtae()
l1.update({4:"HTML"})
print("updated dict in update(): ", l1) 


# remove value on dict

d1 = {1:"java",2:"python",3:"php",4:"c#",5:"c++"}
print("current dict: ",d1)
#using pop()
d1.pop(4)
print("updated dict in pop: ",d1)
# using popitem
d1.popitem()   # last value remove on dict
print("updated dict in popitem: ",d1)
#  using del method 
del d1[2]
print("updated dict in del(): ", d1)
# clear method 
d1.clear()
print("updated dict in clear(): ", d1)


# only key from dict 
d1 = {1:"dog",2:"cat",3:"ox",4:"caw",5:"donkey"}
print("current dict:", d1)
# only key from dict 
k = d1.keys()
print("dict keys: ",k)
# only valuer from dict
v = d1.values()
print("dict values:",v)