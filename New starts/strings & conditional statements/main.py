# create string

str1 = "hello my name is omkar."        #double quote string
str2 = 'my education is not complated.' # single qoute string
str3 = """my education persing in G.H.raisoni collage of wagholi.\t          # multiple line string
    daily travel on collage that karegoan to wagholi.
    collage start timing is 9.00 clock's to 4.00clock's. 
    good Day!."""
print(str1)
print(str2)
print(str3)


#escape sequence character

# next line   (  \n  )
newstr = "my education persing in G.H.raisoni collage of wagholi. \ndaily travel on collage wagholi."  
print(newstr)

# tab space (  \t  )
newstr2 = "my education persing in G.H.raisoni collage of wagholi. \tdaily travel on collage wagholi."
print(newstr2)


# Basic operator

# Concatecation
str1  = "Good "
str2  = "Morning"
str = str1 + str2
print(str)

# length of string

str1 = "Hello"
str2 = "Omkar"
str = str1 + str2
print("len str",len(str))
str1 = str1 + " " + str2
print("len str1",len(str1))
print(str1)

# indexing string

val1 = "Omkar_Wani"
print(val1[0],val1[6],val1[2])

# slicing string

val2 = "omkar_sadashiv_wani"
print(val2[0:5])
print(val2[:14])        # [0:14] this meaning
print(val2[5:])         # [5:len(val2)] this meaning
print(val2[-9:-5])      # [-9:-5] negative slicing
print(val2[:-14])       # example of negative slicing

# string function

intro = "hi my name is Omkar. I am studing on College in Wagholi City."

print(intro.endswith("ty."))        # last value on string 

print(intro.capitalize())              # 1st letter are capital on string

print(intro.replace("hi","hello!."))        # value are repaced in string

print(intro.find("is"))             # find the values index in address

print(intro.count("a"))             # count the value on string

print(intro.casefold())                # all letter are small letter to change.


# practice question

#1

name = input("enter name:")
print("name:",name,"| length of name:",len(name))

# 2
value = "Us currency is $."
print(value.find("$"))

# 3
recap = "my name is Gotya."
print(recap.replace("Gotya","Omkar"))


# Condition statement 

# if statement

num = 24
if (num >= 18):
    print("you are young.")         # gap on this print statement before that called indentation.
                                    # proper spacing 

# if-else statement

num = 17
if(num>= 18):
    print("your are able to voting.")
else:
    print("you are not able.")

# if-elif-else statement

# 1
num = 30
if ((num>=10) and (num<=0)):
    print("num is 1 between 10")
elif((num>= 11) and (num<=20)):
    print("num is 11 between 20")
elif((num>=21) and (num<=30)):
    print("num is 21 between 30")
else:
    print("wrong condition statement..")


# 2
mark = 74
if ((mark<=100) and (mark>=81)):
    print("A Grade")
elif((mark<=80) and (mark>=61)):
    print("B Grade")
elif((mark<=60) and (mark>=41)):
    print("C Grade")
else:
    print("FAIL")

# 3

marks = 72
if(marks>=90):
    print("A Grade")
elif(marks>=80 and marks<90):
    print("B Grade")
elif(marks>=70 and marks<80):
    print("C Grade")
elif(marks>=60 and marks<50):
    print("D Garde")
else: 
    print("FAIL")


# nested if statement

age = 70
if (age>20):
    if(age>50):
        print("rest timing.")
    else:
        print("you are younger.")  
else:
    print("you are child.")


# pratical question

# wap to check if a number entered by the user is even or odd.
user = int(input("Enter number:"))
if(user % 2 == 0 ):
    print("Even Number")
else:
    print("Odd number")


#wap to find the greatest of 3 number entered by the user.
user1 = int(input("Number1:"))
user2 = int(input("Number2:"))
user3 = int(input("Number3:"))
if((user1>user2)and(user1>user3)):
    big_number = "user 1 is big"
elif((user2>user1)and(user2>user3)):
    big_number = "user 2 is big"
else:
    big_number = "user 3 is big"
print(big_number)
    

# wap to check if anumber is a multiple of a 7 or not.

number = 70
if((number%7)==0):
    print("this number are multiple in 7:",number)
else:
    print("not in 7 table:",number)

