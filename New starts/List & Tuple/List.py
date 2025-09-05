# List syntax
list1 = ["omkar","mahesh","karan","jaggu","digu"]
print(list1) 

print(len(list1))       # length of list

print(list1[0])         # list1 0 value is "omkar"

list1[0]="amit"         # allowed in update the list
print(list1)

print(type(list1))

# list Slicing

marks = [87,64,89,31,26,90]
print(marks[1:4])
print(marks[1:])
print(marks[:5])
print(marks[-5:-1])         # negative slicing

# list methods

list = [2,5,3,7,1]

list.append(4)      # append add a value but only one value add one time
print(list)

list.sort()         # accendind order to sort the list
print(list)

list.sort(reverse=True)     # descending order to sort the list
print(list)

list.reverse()          # reverse print the element
print(list)

list.insert(2,9)       # add index 2 the element 9..(2,9) 
print(list)

list.remove(1)          # remove the value in list
print(list)

list.pop()              # last indexing value are delete
print(list)

