# set syntax
name = {"omkar","mahesh","ajay","ganesh","vijay","jay","malhar"}
print("SET:",name)
print(type(name))

# repeated eleement store only one & unordered items
number = {1,2,4,2,3,4,3,1,7,9}
print(number)
set = {"omkar","mahesh","ganesh","kalesh","omkar",2,2.2,True,"ganesh"}
print(set)

# create empty set 

# collection = set()                  # error on this syntax
# print(type(collection))
# print(collection)

# sets methods()

first = {"ok","pk","jk"}
first.add("uk")         # add on element
print(first)
first.add("mk")
first.add(6)
print(first)

first.remove("uk")         # remove on elment
first.remove("pk")
print(first)


second = {1,2,3,"Gh","qwe"}
second.clear()                  # all value remove
print(len(second))
print(second)                    # empty set

third = {8,"vijay","omkar","mahesh"}
print(third.pop())              # remove the random value
print(third.pop())              

# union method()
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1.union(set2))         # combines both set value & returns new
print(set1)
print(set2)


# intersaction method()
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1.intersection(set2))          #combines common value & returns new


# practice Question


#1
# store the following word meaning in a python dictionary:

word = {"table":["a pics of furnicture","list of fact& figure"],
        "cat":"a small animal"}
print(word)


#2
# you are given a list of subject for student. assume on eclassroom is required for 1 subject. how many classroom needed by all student.
subject = {"python","java","c++","python","javascript","java","python","java","c++","c"}
print(len(subject))

#3
#wap to enter a marks of 3 subjects fromthe user and store them in a dictionary.start with on empty dict& add one by one.use subject& marks. 
dict = {}
dict["math"]=(98)
dict["phy"]=(90)
dict["chem"]=95
print(dict)

#4
# figure out a way to store 9 and 9.0 as seperate value in the set.
value = {9,9.0}                 #same value to number store
value1 = {8,8.1}
print(value)
print(value1)

# in-build keyword use
value3 = {("float",9.0),
        ("int",9)
}
print(value3)


v1 = {
        (int,9),
        (float,8.0)
}
print(v1)

