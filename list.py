# creating a list

# this list store in integer values
l1 = [1,2,3,4,5,6,7]
# this list store in string values
l2 = ["omkar","amit","mahesh","karan"]
print("int list: ",l1)
print("string list: ",l2)
# duplicate value in list
l1 = [1,2,3,4,5,6,1,2,3,4]
print("duplicate list: ",l1)

# list contructor
l1 = list(("mango","apple","banana","coconut"))
print(l1)

# list slicing 
l1 = [1,2,3,4,5,6,7,8,9,10]
print("current list: ",l1)
#access the index of 1 values
print("first value:",l1[1])
#access index of  between 1 to 6 values
print("1 to 6 between value: ",l1[1:6])
#access the till od index 6
print("till of index in 6: ",l1[:6])
# last value in list
print("last value: ",l1[-1])


# list item change
x = ["kamal","sahil","vishal","vijay","nikhil","yash"]
print("current list:",x)
x[1:5]=["shree","vaibhav"]
print("updated list:",x)

#insert into list
l1 = [1,2,3,4,5]
print("current list:",l1)  
l1.insert(2,"python")       # inserted in 2 after "python"
print("updated list:", l1)

# extend the list
l1 = [1,2,3,4,5,6,7]
l2 = ['a','b','c','d']
l1.extend(l2)   # extend the list l2 into list of l1
print(l1)


#remove item from list

#remove 
l1 = [1,2,3,4,5,6]
print("current list: ",l1)
l1.remove(2)                    # remove on element 
print("updated list: ",l1)

#pop()    
#pop:- is used to remove last value from list
l1 = [1,2,3,4,5,6]
print("current list: ",l1)
l1.pop()                    # pop method
print("updated list: ",l1)

#del()
# del :- this used to remove item from the index
l1 = [1,2,3,4,5,6]
print("current list: ",l1)
del l1[3]                   # del method
print("updated list: ",l1)

#clear()
#clear :- used on all data are clear on list
l1 = [1,2,3,4,5,6]
print("current list: ",l1)
l1.clear()                      #clear method
print("updated list:",l1)

