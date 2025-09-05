# practical Question

#wap to ask the user to enter names of thier 3 favorite movies & store them in a list.

a = input("enter first movie:")
b = input("enter second movie:")
c = input("enter third movie:")
list = [a,b,c]
print(list)

# wap to check if a list contain in palindrome of element.(use copy method)

list1 = [1,2,1]
list2 = [1,2,3,4]
copy_list= list1.copy()
copy_list.reverse()
if(copy_list == list1):
    print("palindrome")        # palindrome meaning that "the value are seen to first to last or last to first are same."
else:
    print("Not Palindrome")

# wap to count the number of student with the "A"grade in the following tuple.
tuple1 = ("a","c","d","a","b","b","a")
print(tuple1.count("a"))        # count "a"

tuple1 = ["a","c","d","a","b","b","a"]
tuple1.sort()                   # ascennding order number
print(tuple1)

