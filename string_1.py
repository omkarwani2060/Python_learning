# string  

 # single qoute string
print('hello world')

 # double qoute string 
print("hello world")

# multiline string 
a = """python is good language,
    that python are not a snake,
    python is a computer language 
    python use in computer. """
print(a)

# update string 
a = "hello world"
print(a)
print("update string:", a[:6]+"python")

b = "python operater"
print(b)
print("update string:",b[:7]+"string")



# string slicing

a = "hello world"
# access the value of index 1
print("index 1: ",a[1])
# access the value between 1 to 6.
print("index between 1 to 6: ",a[1:6])
# access the till 6
print("index 6: ",a[:6])
#last value from string
print("last value: ",a[-1]) 



# string in-build method

# capitalize() : this method convert the first character are capital in string
a = "hello my friend"
x = a.capitalize()
print(x)

# casefold(): this method convert the all capital into small letter.
a = "What Is yOur naMe"
x = a.casefold()
print(x)

# center() : this is use to string your into center.
a = "python"
print(a)
x = a.center(40)
print(x)

# count(): this method is use to count the repeated word in string.
a = """i love python ,python is not
         a snake, python is computerlanguage."""
x = a.count("o")
print(x)

a = """i love python ,python is not
         a snake, python is computerlanguage."""
x = a.count("python")
print(x)



# compare string 
str1 = "omkar"  
str2 = "omkar"     # this string are same to true 
result = str1 == str2
print(result)


str1 = "omkar"
str2 = "wani"      # this string are different to false
result = str1 == str2
print(result)

str1 = "a"
str2 = "b"          # this follow in dictionary 
result = str1 < str2        # a is small than b
print(result)

str1 = "a"
str2 = "x"
result = str1 > str2
print(result)
