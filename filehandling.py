# file creating
#open("file name","permission")

s = "babubali is the most popular movie in world"
file = open("babhubali.txt","w")
file.write(s)
print("file created")
file.close()


# file read 

file = open("babhubali.txt","r")
filecontent = file.read()
print(filecontent)

# list store into file 

l1 = ["java","python","php","html","css"]
file = open("demo2.txt","w")
file.writelines(l1)
print("file created")
file.close()

# read list from file 

file = open("demo2.txt","r")
filecontent = file.readlines()
print(filecontent)


# appending the value into file 

s = "babhubali is most large graphical movie. "
file = open("babhubali.txt","a")
file.write(s)
print("file updated")
file.close()


# read file 
file = open("babhubali.txt","r")
filecontent = file.read()
print(filecontent)
