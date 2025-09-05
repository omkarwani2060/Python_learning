
user = input("enter your name: ")
print(f"good afternoon {user}")

letter = '''Dear name
            you are selectrd!
            date'''
print(letter.replace("name" , "omkar").replace("date","19/11/2024"))

name = "i am good  boy  and  very  smart."
print(name.find("  "))  # find double space 

name = "i am good  boy  and  very  smart."
print(name.replace("  "," "))  #  double space to replace on single space

# using escape sequence character

letter = "Dear Omkar, \n\tthis python cource is nice \n thanks!"
print(letter)
