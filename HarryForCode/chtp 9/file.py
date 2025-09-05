
# file read

# f = open("hello.txt","r")
# data=f.read()
# print(data)
# f.close()

# file write

name = "Omkar Sadashiv Wani"
f = open("name.txt","w")
f.write(name)
f.close()

# readlines keyword

# f = open("name.txt")
# data = f.readlines()
# print(data,type(data))
# f.close()

# readline keyword

# f = open("name.txt")
# line1 = f.readline()
# print(line1,type(line1))
# line2 = f.readline()
# print(line2,type(line2))
# line3 = f.readline()
# print(line3,type(line3))

# f.close()

#while loop to print line

# f = open("name.txt")
# data = f.readline()
# while (data != ""):
#     print(data,end="")
#     data = f.readline()
# f.close()


# file open append

# data = "i am start for coding."
# f = open("hello.txt", "a")
# f.write(data)
# f.close()

# with keyword using file i/o

# with open("hello.txt",) as f:
#     data = f.read()
# print(data)         # you dont have close the file 
#                     # file close automatically 

   
